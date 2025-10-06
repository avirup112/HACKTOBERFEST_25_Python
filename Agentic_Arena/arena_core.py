"""
Core orchestration engine for AgentArena.
Manages agent interactions, memory, and conversation flow.
"""

import yaml
import json
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from datetime import datetime
import asyncio

from langchain.schema import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_anthropic import ChatAnthropic

from agents.base_agent import BaseAgent
from agents.engineer_agent import EngineerAgent
from agents.marketer_agent import MarketerAgent
from agents.finance_agent import FinanceAgent
from agents.legal_agent import LegalAgent
from agents.moderator_agent import ModeratorAgent
from memory.faiss_store import ConversationMemory


@dataclass
class ConversationTurn:
    agent_name: str
    message: str
    timestamp: datetime
    round_number: int


class AgentArena:
    def __init__(self, config_path: str = "config.yaml"):
        self.config = self._load_config(config_path)
        self.agents: Dict[str, BaseAgent] = {}
        self.memory = ConversationMemory()
        self.conversation_history: List[ConversationTurn] = []
        self.current_round = 0
        
        self._initialize_llm()
        self._initialize_agents()
    
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        with open(config_path, 'r') as file:
            return yaml.safe_load(file)
    
    def _initialize_llm(self):
        """Initialize the LLM based on config."""
        llm_config = self.config['llm_config']
        provider = llm_config['provider']
        
        if provider == "groq":
            self.llm = ChatGroq(
                model=llm_config['model'],
                temperature=llm_config['temperature'],
                max_tokens=llm_config['max_tokens']
            )
        elif provider == "openai":
            self.llm = ChatOpenAI(
                model=llm_config['model'],
                temperature=llm_config['temperature'],
                max_tokens=llm_config['max_tokens']
            )
        elif provider == "anthropic":
            self.llm = ChatAnthropic(
                model=llm_config['model'],
                temperature=llm_config['temperature'],
                max_tokens=llm_config['max_tokens']
            )
    
    def _initialize_agents(self):
        """Initialize all agents based on config."""
        agent_classes = {
            'engineer': EngineerAgent,
            'marketer': MarketerAgent,
            'finance': FinanceAgent,
            'legal': LegalAgent,
            'moderator': ModeratorAgent
        }
        
        for agent_type, agent_config in self.config['agents'].items():
            if agent_type in agent_classes:
                self.agents[agent_type] = agent_classes[agent_type](
                    config=agent_config,
                    llm=self.llm,
                    memory=self.memory
                )
    
    async def run_arena(self, user_query: str) -> Dict[str, Any]:
        """Main orchestration method for running the agent arena."""
        print(f"🎯 Starting AgentArena with query: {user_query}")
        
        # Initialize conversation
        self.conversation_history = []
        self.current_round = 0
        
        # Store user query in memory
        if self.config['arena_config']['enable_memory']:
            self.memory.add_message("user", user_query)
        
        # Get arena mode
        mode = self.config['arena_config']['mode']
        max_rounds = self.config['arena_config']['max_rounds']
        
        if mode == "collaboration":
            return await self._run_collaboration_mode(user_query, max_rounds)
        elif mode == "debate":
            return await self._run_debate_mode(user_query, max_rounds)
    
    async def _run_collaboration_mode(self, user_query: str, max_rounds: int) -> Dict[str, Any]:
        """Run agents in collaboration mode."""
        agent_responses = {}
        
        # Round 1: Initial responses from all agents
        print("🤝 Round 1: Initial Agent Responses")
        for agent_name, agent in self.agents.items():
            if agent_name != 'moderator':
                response = await agent.generate_response(user_query, self.conversation_history)
                agent_responses[agent_name] = response
                
                # Add to conversation history
                turn = ConversationTurn(
                    agent_name=agent_name,
                    message=response,
                    timestamp=datetime.now(),
                    round_number=1
                )
                self.conversation_history.append(turn)
                print(f"✅ {agent.config['name']}: {response[:100]}...")
        
        # Additional rounds for refinement
        for round_num in range(2, max_rounds + 1):
            print(f"🔄 Round {round_num}: Agent Refinements")
            
            for agent_name, agent in self.agents.items():
                if agent_name != 'moderator':
                    # Get context from other agents
                    context = self._build_context_for_agent(agent_name)
                    refined_response = await agent.refine_response(user_query, context)
                    
                    if refined_response:
                        agent_responses[agent_name] = refined_response
                        turn = ConversationTurn(
                            agent_name=agent_name,
                            message=refined_response,
                            timestamp=datetime.now(),
                            round_number=round_num
                        )
                        self.conversation_history.append(turn)
        
        # Final synthesis by moderator
        print("🎯 Final Synthesis by Moderator")
        moderator = self.agents['moderator']
        final_synthesis = await moderator.synthesize_responses(user_query, agent_responses)
        
        return {
            'user_query': user_query,
            'mode': 'collaboration',
            'agent_responses': agent_responses,
            'final_synthesis': final_synthesis,
            'conversation_history': [
                {
                    'agent': turn.agent_name,
                    'message': turn.message,
                    'timestamp': turn.timestamp.isoformat(),
                    'round': turn.round_number
                }
                for turn in self.conversation_history
            ]
        }
    
    async def _run_debate_mode(self, user_query: str, max_rounds: int) -> Dict[str, Any]:
        """Run agents in debate mode."""
        # TODO: Implement debate mode logic
        pass
    
    def _build_context_for_agent(self, current_agent: str) -> str:
        """Build context from other agents' responses."""
        context_parts = []
        
        for turn in self.conversation_history:
            if turn.agent_name != current_agent:
                agent_config = self.config['agents'].get(turn.agent_name, {})
                agent_name = agent_config.get('name', turn.agent_name)
                context_parts.append(f"{agent_name}: {turn.message}")
        
        return "\n\n".join(context_parts)
    
    def get_conversation_summary(self) -> Dict[str, Any]:
        """Get a summary of the current conversation."""
        return {
            'total_turns': len(self.conversation_history),
            'agents_participated': list(set(turn.agent_name for turn in self.conversation_history)),
            'rounds_completed': self.current_round,
            'last_update': datetime.now().isoformat()
        }