from typing import Dict, Any
from .base_agent import BaseAgent, AgentConfig
from ..core.prompts.agent_prompts import TEXT_ANALYZER_PROMPT
import json

class TextAnalyzerAgent(BaseAgent):
    def __init__(self):
        config = AgentConfig(
            name="TextAnalyzer",
            description="分析用户输入内容和语义"
        )
        super().__init__(config)
        self.chain = self.create_chain(TEXT_ANALYZER_PROMPT)

    async def process(self, user_input: str) -> Dict[str, Any]:
        try:
            response = await self.chain.ainvoke({"user_input": user_input})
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
                    "key_events": [],
                    "related_persons": [],
                    "time_mentions": "",
                    "self_evaluation_pattern": "",
                    "implicit_stress_signals": []
                }
            }

    async def analyze(self, user_input: str) -> Dict[str, Any]:
        return await self.process(user_input)
