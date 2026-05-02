from typing import Dict, Any, Optional
from .base_agent import BaseAgent, AgentConfig
from .emotion_recognizer import EmotionRecognizerAgent
from .text_analyzer import TextAnalyzerAgent
from .stress_classifier import StressClassifierAgent
from .suggestion_generator import SuggestionGeneratorAgent
from .review_agent import ReviewAgent
from .reminder_agent import ReminderAgent
from ..core.memory.manager import MemoryManager
from ..core.context.manager import ContextManager
import redis
import json
from datetime import datetime

class MainControllerAgent:
    def __init__(self, redis_client: redis.Redis):
        self.emotion_recognizer = EmotionRecognizerAgent()
        self.text_analyzer = TextAnalyzerAgent()
        self.stress_classifier = StressClassifierAgent()
        self.suggestion_generator = SuggestionGeneratorAgent()
        self.review_agent = ReviewAgent()
        self.reminder_agent = ReminderAgent()
        self.memory_manager = MemoryManager(redis_client)
        self.context_manager = ContextManager()

    async def process_user_input(self, user_id: int, user_input: str) -> Dict[str, Any]:
        try:
            emotion_result = await self.emotion_recognizer.analyze(user_input)
            emotion_data = emotion_result.get("data", {})
            
            text_result = await self.text_analyzer.analyze(user_input)
            text_data = text_result.get("data", {})
            
            stress_result = await self.stress_classifier.classify(text_data, emotion_data)
            stress_data = stress_result.get("data", {})
            
            await self.memory_manager.update_short_term(user_id, {
                "emotion": emotion_data,
                "text_analysis": text_data,
                "stress": stress_data,
                "raw_input": user_input
            })
            
            self.context_manager.add_interaction(
                user_id, 
                "user", 
                user_input,
                {"emotion_type": emotion_data.get("primary_emotion")}
            )
            
            user_history = self.context_manager.get_conversation_string(user_id, limit=5)
            
            suggestion_result = await self.suggestion_generator.generate(
                user_history,
                emotion_data,
                stress_data
            )
            
            response_data = self._format_response(emotion_data, stress_data, suggestion_result)
            
            self.context_manager.add_interaction(
                user_id,
                "assistant",
                response_data["message"],
                {"suggestions": suggestion_result.get("data", {}).get("suggestions", [])}
            )
            
            should_review = await self._check_review_needed(user_id)
            review_data = None
            if should_review:
                review_data = await self._trigger_review(user_id)
            
            return {
                "success": True,
                "emotion_analysis": emotion_data,
                "text_analysis": text_data,
                "stress_analysis": stress_data,
                "suggestions": suggestion_result.get("data", {}).get("suggestions", []),
                "response": response_data,
                "review_triggered": should_review,
                "review_data": review_data
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "response": {
                    "message": "抱歉，我现在遇到了一些问题，请稍后再试。",
                    "emotion_state": "neutral"
                }
            }

    def _format_response(
        self, 
        emotion_data: Dict[str, Any],
        stress_data: Dict[str, Any],
        suggestion_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        emotion_type = emotion_data.get("primary_emotion", "平静")
        emotion_intensity = emotion_data.get("emotion_intensity", 5)
        primary_stress = stress_data.get("primary_stress", "未知")
        suggestions = suggestion_result.get("data", {}).get("suggestions", [])
        
        if emotion_intensity >= 7:
            message = f"我能感受到你现在{emotion_type}，强度也比较高。{primary_stress}可能是主要原因之一。"
        elif emotion_intensity >= 4:
            message = f"你现在的情绪主要是{emotion_type}，有些{primary_stress}也在影响你。"
        else:
            message = f"你的情绪状态总体是{emotion_type}，这很好。"
        
        if suggestions:
            message += "\n\n针对你的情况，我有以下建议："
            for i, suggestion in enumerate(suggestions[:3], 1):
                message += f"\n{i}. {suggestion.get('title', '建议')}: {suggestion.get('description', '')}"
        
        return {
            "message": message,
            "emotion_state": emotion_type,
            "stress_level": stress_data.get("stress_level", 5)
        }

    async def _check_review_needed(self, user_id: int) -> bool:
        short_term = await self.memory_manager.get_short_term(user_id)
        if len(short_term) >= 10:
            return True
        return False

    async def _trigger_review(self, user_id: int) -> Optional[Dict[str, Any]]:
        try:
            short_term = await self.memory_manager.get_short_term(user_id)
            emotion_history = [item["data"]["emotion"] for item in short_term if "emotion" in item["data"]]
            analysis_history = [item["data"]["stress"] for item in short_term if "stress" in item["data"]]
            
            review_result = await self.review_agent.conduct_review(emotion_history, analysis_history)
            return review_result.get("data")
        except Exception as e:
            return None

    async def generate_reminder(self, user_id: int, user_preferences: Dict[str, Any]) -> Dict[str, Any]:
        try:
            short_term = await self.memory_manager.get_short_term(user_id)
            current_state = short_term[-1]["data"] if short_term else {}
            
            reminder_result = await self.reminder_agent.generate_reminder(
                current_state,
                user_preferences,
                ""
            )
            
            return {
                "success": True,
                "reminder": reminder_result.get("data", {})
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
