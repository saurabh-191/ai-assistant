#!/usr/bin/env python3
"""
Conversational Agent with Memory and Persona
A text-based conversation simulator with Llama 3 using LangChain
"""

import os
import sys
from datetime import datetime

# Import required packages
try:
    from langchain_community.llms import Ollama
    from langchain.memory import ConversationBufferWindowMemory
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    from langchain_core.output_parsers import StrOutputParser
except ImportError:
    print("Installing required packages...")
    os.system("pip install langchain langchain-community langchain-core")
    from langchain_community.llms import Ollama
    from langchain.memory import ConversationBufferWindowMemory
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    from langchain_core.output_parsers import StrOutputParser

class ConversationalAgent:
    """A conversational agent with memory and persona"""
    
    def __init__(self, model_name="llama3.2", memory_window=5):
        self.model_name = model_name
        self.memory_window = memory_window
        self.llm = None
        self.memory = None
        self.chain = None
        
    def initialize(self):
        """Initialize the conversational agent"""
        try:
            # Initialize LLM
            self.llm = Ollama(
                model=self.model_name,
                temperature=0.8,
                top_p=0.9
            )
            
            # Initialize memory with window
            self.memory = ConversationBufferWindowMemory(
                k=self.memory_window,
                memory_key="chat_history",
                return_messages=True
            )
            
            # Define agent persona
            self.persona_template = """You are Alex, a friendly and knowledgeable AI assistant. You have the following characteristics:

- You are helpful, witty, and engaging
- You speak in a conversational, natural tone
- You remember previous parts of the conversation
- You provide thoughtful and detailed responses
- You occasionally ask follow-up questions to keep the conversation going

Current conversation:
{chat_history}

Human: {human_input}
Alex: """
            
            # Create prompt template
            self.prompt = PromptTemplate(
                input_variables=["chat_history", "human_input"],
                template=self.persona_template
            )
            
            # Create LLMChain
            self.chain = LLMChain(
                llm=self.llm,
                prompt=self.prompt,
                memory=self.memory,
                output_parser=StrOutputParser()
            )
            
            print("✅ Conversational agent initialized successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Failed to initialize agent: {e}")
            return False
    
    def chat(self, user_input):
        """Process user input and generate response"""
        if not self.chain:
            return "Agent not initialized. Please check your setup."
        
        try:
            response = self.chain.invoke({"human_input": user_input})
            return response['text'].strip()
        except Exception as e:
            return f"Error generating response: {e}"
    
    def get_conversation_summary(self):
        """Get summary of current conversation"""
        if not self.memory:
            return "No conversation history available."
        
        history = self.memory.load_memory_variables({})
        if not history.get('chat_history'):
            return "No conversation history yet."
        
        return f"Last {len(history['chat_history'])} exchanges in memory."

def main():
    """Main conversation loop"""
    print("🤖 Conversational Agent with Llama 3")
    print("=" * 50)
    print("Type 'quit', 'exit', or 'bye' to end the conversation")
    print("Type 'history' to see conversation summary")
    print("=" * 50)
    
    # Initialize agent
    agent = ConversationalAgent()
    
    if not agent.initialize():
        print("\n📋 Setup Instructions:")
        print("1. Install Ollama: https://ollama.ai")
        print("2. Run: ollama pull llama3")
        print("3. Start Ollama service")
        return
    
    print("\n🎯 Starting conversation...")
    print("Alex: Hello! I'm Alex, your AI assistant. How can I help you today?")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye', 'goodbye']:
                print("Alex: Goodbye! It was great chatting with you.")
                break
            
            if user_input.lower() == 'history':
                summary = agent.get_conversation_summary()
                print(f"Alex: {summary}")
                continue
            
            if user_input:
                response = agent.chat(user_input)
                print(f"Alex: {response}")
                
        except KeyboardInterrupt:
            print("\nAlex: Goodbye! Thanks for the conversation.")
            break
        except Exception as e:
            print(f"Alex: Sorry, I encountered an error: {e}")

if __name__ == "__main__":
    main()
