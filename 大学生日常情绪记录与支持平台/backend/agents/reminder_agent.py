from typing import Dict, Any
from .base_agent import BaseAgent, AgentConfig
from ..core.prompts.agent_prompts import REMINDER_AGENT_PROMPT
import json
from datetime import datetime

class ReminderAgent(BaseAgent):
    def __init__(self):
        config = AgentConfig(
            name="ReminderAgent",
            description="生成定时提醒和关怀消息"
        )
        super().__init__(config)
        self.chain = self.create_chain(REMINDER_AGENT_PROMPT)

    async def process(
        self, 
        current_state: Dict[str, Any], 
        user_preferences: Dict[str, Any],
        last_reminder_time: str
    ) -> Dict[str, Any]:
        try:
            response = await self.chain.ainvoke({
                "current_state": json.dumps(current_state, ensure_ascii=False),
                "user_preferences": json.dumps(user_preferences, ensure_ascii=False),
                "last_reminder_time": last_reminder_time or "暂无"
            })
            result_text = response['text'] if isinstance(response, dict) else str(response)
            result_text = result_text.strip()
            
            if result_text.startswith("```json"):
                result_text = result_text[7:]
            if result_text.startswith("```"):
                result_text = result_text[3:]
            if result_text.endswith("```"):
                result_text = result_text[:-3]
            
            result = json.loads(result_text.strip())
            return {
                "success": True,
                "data": result,
                "raw_response": result_text
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "data": {
                    "message": "今天感觉怎么样？记得照顾好自己哦 💙",
                    "reminder_type": "check_in",
                    "urgency": "low"
                }
            }

    async def generate_reminder(
        self, 
        current_state: Dict[str, Any], 
        user_preferences: Dict[str, Any],
        last_reminder_time: str
    ) -> Dict[str, Any]:
        return await self.process(current_state, user_preferences, last_reminder_time)
