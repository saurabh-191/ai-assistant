#!/usr/bin/env python3
"""
LangChain script to connect to local Llama 3 model
This script provides multiple ways to connect to a local Llama 3 model
"""

import os
import sys

# Check for required packages
try:
    from langchain_community.llms import Ollama
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.messages import HumanMessage, SystemMessage
except ImportError:
    print("Installing required packages...")
    os.system("pip install langchain langchain-community langchain-core")
    from langchain_community.llms import Ollama
    from langchain_community.chat_models import ChatOllama
    from langchain_core.prompts import ChatPromptTemplate
    from langchain_core.output_parsers import StrOutputParser
    from langchain_core.messages import HumanMessage, SystemMessage

class Llama3LangChain:
    """Main class for connecting to local Llama 3 model"""
    
    def __init__(self, model_name="llama3.2", base_url="http://localhost:11434"):
        self.model_name = model_name
        self.base_url = base_url
        self.llm = None
        self.chat = None
        
    def initialize(self):
        """Initialize connection to Llama 3"""
        try:
            # Initialize LLM for text completion
            self.llm = Ollama(
                model=self.model_name,
                base_url=self.base_url,
                temperature=0.7,
                top_p=0.9
            )
            
            # Initialize chat model
            self.chat = ChatOllama(
                model=self.model_name,
                base_url=self.base_url,
                temperature=0.7
            )
            
            print(f"✅ Connected to {self.model_name}")
            return True
            
        except Exception as e:
            print(f"❌ Connection failed: {e}")
            print("\n📋 Setup Instructions:")
            print("1. Install Ollama: https://ollama.ai")
            print("2. Run: ollama pull llama3")
            print("3. Start Ollama service")
            return False
    
    def generate_text(self, prompt):
        """Generate text using Llama 3"""
        if not self.llm:
            return None
        return self.llm.invoke(prompt)
    
    def chat_with_llama(self, message, system_prompt=None):
        """Chat with Llama 3"""
        if not self.chat:
            return None
            
        messages = []
        if system_prompt:
            messages.append(SystemMessage(content=system_prompt))
        messages.append(HumanMessage(content=message))
        
        response = self.chat.invoke(messages)
        return response.content
    
    def create_qa_chain(self):
        """Create a Q&A chain"""
        if not self.chat:
            return None
            
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a helpful AI assistant. Answer questions clearly and concisely."),
            ("human", "{question}")
        ])
        
        return prompt | self.chat | StrOutputParser()

def main():
    """Main function"""
    print("🦙 Llama 3 LangChain Connector")
    print("=" * 50)
    
    # Initialize connector
    connector = Llama3LangChain()
    
    if not connector.initialize():
        return
    
    # Interactive demo
    print("\n🎯 Interactive Demo:")
    print("Type 'quit' to exit")
    
    chain = connector.create_qa_chain()
    
    while True:
        question = input("\n💬 Ask a question: ").strip()
        if question.lower() in ['quit', 'exit', 'q']:
            break
            
        if question:
            response = chain.invoke({"question": question})
            print(f"\n🤖 Llama 3: {response}")

if __name__ == "__main__":
    main()
