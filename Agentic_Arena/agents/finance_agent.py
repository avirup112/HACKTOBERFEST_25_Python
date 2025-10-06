# agents/finance_agent.py
"""
Finance Agent - Focuses on financial analysis and business models.
"""

from typing import List, Any
from agents.base_agent import BaseAgent
from tools.calculator import Calculator


class FinanceAgent(BaseAgent):
    def __init__(self, config, llm, memory):
        super().__init__(config, llm, memory)
        self.tools = [Calculator()]
    
    def get_tools(self) -> List[Any]:
        return self.tools
    
    async def generate_response(self, user_query: str, conversation_history: List = None) -> str:
        """Generate financial analysis and business model."""
        enhanced_prompt = f"""
        As {self.name}, analyze the financial aspects of: {user_query}
        
        Focus on:
        - Revenue model and streams
        - Cost structure and projections
        - Break-even analysis
        - Funding requirements
        - ROI projections
        - Financial risks
        - Pricing strategy
        
        Provide detailed financial assessment with numbers where possible.
        """
        
        messages = self._build_messages(enhanced_prompt)
        response = await self.llm.ainvoke(messages)
        
        self.memory.add_message(self.name, response.content)
        return response.content
