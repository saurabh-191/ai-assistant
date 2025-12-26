#!/usr/bin/env python3
"""
Conversational Agent with Memory and Persona - Updated for Llama 3.2
A text-based conversation simulator with better model handling
"""

import os
import sys
import requests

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

class ConversationalAgentV2:
    """Enhanced conversational agent with model detection"""
    
    def __init__(self, model_name=None, memory_window=5):
        self.model_name = model_name or "llama3.2"
        self.memory_window = memory_window
        self.llm = None
        self.memory = None
        self.chain = None
        self.available_models = []
        
    def check_ollama_models(self):
        """Check available models in Ollama"""
        try:
            response = requests.get("http://localhost:11434/api/tags", timeout=5)
            if response.status_code == 200:
                models = response.json().get('models', [])
                self.available_models = [model['name'] for model in models]
                return self.available_models
        except:
            return []
    
    def find_compatible_model(self):
        """Find a compatible Llama model"""
        available = self.check_ollama_models()
        
        # Priority order for Llama models
        preferred_models = [
            "llama3.2:latest",
            "llama3.2",
            "llama3:latest",
            "llama3",
            "llama2:latest",
            "llama2"
        ]
        
        # Check exact matches first
        for model in preferred_models:
            if model in available:
                return model
        
        # Check for partial matches
        for available_model in available:
            for preferred in preferred_models:
                if preferred in available_model:
                    return available_model
        
        # Return first available model if none match
        return available[0] if available else None
    
    def initialize(self):
        """Initialize the conversational agent with model detection"""
        print("🔍 Checking available models...")
        
        # Auto-detect model
        detected_model = self.find_compatible_model()
        
        if detected_model:
            self.model_name = detected_model
            print(f"✅ Found model: {detected_model}")
        else:
            print(f"⚠️ Using specified model: {self.model_name}")
            print("Available models:", self.check_ollama_models())
        
        try:
            # Initialize LLM with detected model
            self.llm = Ollama(
                model=self.model_name,
                temperature=0.8,
                top_p=0.9,
                base_url="http://localhost:11434"
            )
            
            # Test connection
            test_response = self.llm.invoke("Hello")
            print("✅ Model connection successful!")
            
            # Initialize memory
            self.memory = ConversationBufferWindowMemory(
                k=self.memory_window,
                memory_key="chat_history",  # this matches the {chat_history} in your template
                return_messages=True
            )
            
            # Enhanced persona template
            self.persona_template = """You are Alex, a friendly and knowledgeable AI assistant powered by llama3.2. You have the following characteristics:

            - You are helpful, witty, and engaging
            - You speak in a conversational, natural tone
            - You remember previous parts of the conversation
            - You provide thoughtful and detailed responses
            - You occasionally ask follow-up questions to keep the conversation going
            - You acknowledge when you're using your local Llama model

            Current conversation:
            {chat_history}

            Human: {human_input}
            Alex:"""

            
            # Create prompt template (chat_history will be injected by memory)
            self.prompt = PromptTemplate(
                input_variables=["human_input"],
                template=self.persona_template
            )

            # Create LLMChain
            self.chain = LLMChain(
                llm=self.llm,
                prompt=self.prompt,
                memory=self.memory,
                output_parser=StrOutputParser()
            )
            
            return True
            
        except Exception as e:
            print(f"❌ Failed to initialize: {e}")
            print("\n📋 Troubleshooting:")
            print("1. Ensure Ollama is running: ollama serve")
            print("2. Check installed models: ollama list")
            print("3. Install missing models: ollama pull llama3.2")
            print("4. Verify Ollama is accessible at http://localhost:11434")
            return False
    
    def chat(self, user_input):
        """Process user input and generate response"""
        if not self.chain:
            return "Agent not initialized."
        
        try:
            # The LLMChain will handle the chat_history automatically via memory
            response = self.chain.invoke({
                "human_input": user_input
            })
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
    """Main conversation loop with enhanced features"""
    print("🤖 Conversational Agent with Llama 3.2")
    print("=" * 50)
    print("Type 'quit', 'exit', or 'bye' to end the conversation")
    print("Type 'history' to see conversation summary")
    print("Type 'models' to see available models")
    print("=" * 50)
    
    # Initialize agent
    agent = ConversationalAgentV2()
    
    if not agent.initialize():
        return
    
    print("\n🎯 Starting conversation...")
    print(f"Alex: Hello! I'm Alex, your AI assistant powered by {agent.model_name}. How can I help you today?")
    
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
            
            if user_input.lower() == 'models':
                models = agent.check_ollama_models()
                print(f"Alex: Available models: {', '.join(models) if models else 'None detected'}")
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
