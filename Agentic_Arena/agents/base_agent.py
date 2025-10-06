"""
Base agent class that all specialized agents inherit from   
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
from langchain.schema import BaseMessage, HumanMessage, SystemMessage
from memory.faiss_store import ConversationMemory

class BaseAgent(ABC):
    def __init__(self,config: Dict[str,Any], llm, memory: ConversationMemory):
        self.config = config
        self.llm = llm
        self.memory = memory
        self.name = config['name']
        self.role = config['role']
        self.skills = config['skills']
        self.personality = config['personality']
        self.system_prompt = config['system_prompt']
        
    def _build_messages(self, user_query: str, context: str ="") -> List[BaseMessage]:
        """Build message chain for LLM.
        """
        messages = [
            SystemMessage(content=f"""
            You are {self.name}, a {self.role}.
            
            Your skills: {', '.join(self.skills)}
            Your personality: {self.personality}
            
            {self.system_prompt}
            
            Provide focused, actionable insights from your expertise area.
            Be concise but thorough. Stay in character.
            """)
        ]
        
        if context:
            messages.append(HumanMessage(content=f"Context from other agents:\n{context}"))
            
        messages.append(HumanMessage(content=f"User Query: {user_query}"))
        
        return messages
    
    async def generate_response(self, user_query: str, conversation_history: List = None) -> str:
        """Generate intial response to user query."""
        messages = self._build_messages(user_query)
        response = await self.llm.ainvoke(messages)
        
        # Store in memory if enabled
        self.memory.add_message(self.name, response.content)
        
        return response.content
    
    async def refine_response(self, user_query: str, context: str) -> Optional:
        """Refine response based on other agent's input."""
        if not context:
            return None
        
        messages = self._build_messages(user_query, context)
        messages.append(HumanMessage(content="Based on the context above, refine or expand your previous response. If no changes needed, return None."))
        
        response = await self.llm.ainvoke(messages)
        return response.content if response.content.strip().lower() != 'none' else None
    
    @abstractmethod
    def get_tools(self) -> List[Any]:
        """Return list of tools this agent can use"""
        pass
    