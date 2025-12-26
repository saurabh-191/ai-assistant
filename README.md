# Llama 3 LangChain Connector

This script provides a simple and effective way to connect to your local Llama 3 model using LangChain.

## Setup Instructions

### 1. Install Ollama
Download and install Ollama from [https://ollama.ai](https://ollama.ai)

### 2. Install Llama 3
Open your terminal and run:
```bash
ollama pull llama3
```

### 3. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Script
```bash
python llama3_connector.py
```

## Usage

The script provides several ways to interact with your local Llama 3 model:

1. **Text Generation**: Simple text completion
2. **Chat Interface**: Interactive chat with the model
3. **Q&A Chain**: Structured question-answering with LangChain

## Features

- ✅ Easy setup and configuration
- ✅ Multiple interaction modes
- ✅ Error handling and user guidance
- ✅ Interactive command-line interface
- ✅ LangChain integration with prompts and chains

## Troubleshooting

If you encounter connection issues:

1. Make sure Ollama is running: `ollama serve`
2. Verify Llama 3 is installed: `ollama list`
3. Check the model name matches your installation
4. Ensure the base URL is correct (default: http://localhost:11434)

## Alternative Setup

If you're using a different local inference server (like llama.cpp directly), you can modify the connection parameters in the `Llama3LangChain` class.
