from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

class AgentConfig(BaseModel):
    name: str
    description: str
    model_name: str = "gpt-4"
    temperature: float = 0.7
    max_tokens: int = 2000

class BaseAgent(ABC):
    def __init__(self, config: AgentConfig):
        self.config = config
        self.llm = ChatOpenAI(
            model=config.model_name,
            temperature=config.temperature,
            max_tokens=config.max_tokens,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )

    @abstractmethod
    async def process(self, input_data: Any) -> Dict[str, Any]:
        pass

    def create_chain(self, prompt_template: str) -> LLMChain:
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=self._get_input_variables(prompt_template)
        )
        return LLMChain(llm=self.llm, prompt=prompt)

    def _get_input_variables(self, template: str) -> list:
        import re
        pattern = r'\{(\w+)\}'
        return re.findall(pattern, template)

    async def invoke_llm(self, prompt: str) -> str:
        return await self.llm.ainvoke(prompt)

    def get_context_summary(self, context: list) -> str:
        if not context:
            return ""
        return "\n".join([f"- {item}" for item in context[-5:]])
