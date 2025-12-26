# Conversational Agent Usage Guide

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Llama 3
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Pull Llama 3 model
ollama pull llama3
```

### 3. Run the Conversational Agent
```bash
python conversational_agent.py
```

## Features Implemented

### ✅ ConversationBufferWindowMemory
- **Memory Window**: 5 conversational turns by default
- **Function**: Remembers the last few exchanges for context
- **Usage**: Automatically managed within the agent

### ✅ PromptTemplate with Persona
- **Persona**: "Alex" - friendly, knowledgeable AI assistant
- **Characteristics**: 
  - Conversational and natural tone
  - Helpful and engaging responses
  - Remembers conversation context
  - Asks follow-up questions

### ✅ LLMChain for Terminal Conversation
- **Implementation**: Complete conversation loop in terminal
- **Interaction**: Real-time chat with the AI
- **Commands**: 
  - Type messages to chat
  - Type 'quit', 'exit', 'bye' to end
  - Type 'history' to see conversation summary

## Example Conversation

```
🤖 Conversational Agent with Llama 3
==================================================
Type 'quit', 'exit', or 'bye' to end the conversation
Type 'history' to see conversation summary
==================================================

🎯 Starting conversation...
Alex: Hello! I'm Alex, your AI assistant. How can I help you today?

You: What's the weather like today?
Alex: I don't have access to real-time weather data, but I'd be happy to help you with other topics! What would you like to discuss?

You: Tell me about machine learning
Alex: Machine learning is a fascinating field! It's essentially teaching computers to learn patterns from data without being explicitly programmed for every scenario...

You: history
Alex: Last 3 exchanges in memory.
```

## Customization

### Modify Memory Window
Change the `memory_window` parameter in the `ConversationalAgent` initialization:
```python
agent = ConversationalAgent(memory_window=10)  # Remember 10 exchanges
```

### Modify Persona
Edit the `persona_template` in the `ConversationalAgent` class to change Alex's personality, tone, or characteristics.

### Change Model
Use a different model by changing the `model_name` parameter:
```python
agent = ConversationalAgent(model_name="llama2")  # Use Llama 2 instead
```

## Troubleshooting

If you get connection errors:
1. Ensure Ollama is running: `ollama serve`
2. Check if Llama 3 is installed: `ollama list`
3. Verify the model name matches your installation
4. Check if the base URL is correct (default: http://localhost:11434)
