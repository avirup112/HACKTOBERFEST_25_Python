# agents/engineer_agent.py
"""
Engineer Agent - Focuses on technical feasibility and implementation.
"""

from typing import List, Any
from agents.base_agent import BaseAgent
from tools.calculator import Calculator
from tools.web_search import WebSearch


class EngineerAgent(BaseAgent):
    def __init__(self, config, llm, memory):
        super().__init__(config, llm, memory)
        self.tools = [Calculator(), WebSearch()]
    
    def get_tools(self) -> List[Any]:
        return self.tools
    
    async def generate_response(self, user_query: str, conversation_history: List = None) -> str:
        """Generate technical analysis and implementation approach."""
        enhanced_prompt = f"""
        As {self.name}, analyze the technical aspects of: {user_query}
        
        Focus on:
        - Technical feasibility
        - Implementation approach
        - Technology stack recommendations
        - Potential technical challenges
        - Scalability considerations
        - Security implications
        
        Provide a structured technical assessment.
        """
        
        messages = self._build_messages(enhanced_prompt)
        response = await self.llm.ainvoke(messages)
        
        self.memory.add_message(self.name, response.content)
        return response.content
