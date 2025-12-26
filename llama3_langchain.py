#!/usr/bin/env python3
"""
LangChain script to connect to local Llama 3 model
This script demonstrates how to use LangChain with a locally running Llama 3 model
via Ollama or similar local inference server.
"""

import os
from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.schema import StrOutputParser

def setup_llama3_model(model_name: str = "llama3.2") -> Ollama:
    """
    Set up and return the Llama 3 model using Ollama
    
    Args:
        model_name: Name of the model (default: "llama3")
    
    Returns:
        Ollama: Configured Llama 3 model instance
    """
    try:
        llm = Ollama(
            model=model_name,
            temperature=0.7,
            top_p=0.9,
            num_predict=512
        )
        return llm
    except Exception as e:
        print(f"Error setting up model: {e}")
        print("Make sure Ollama is running and Llama 3 is installed")
        print("Install Ollama from: https://ollama.ai")
        print("Install Llama 3 with: ollama pull llama3")
        return None

def create_simple_chain(llm: Ollama) -> LLMChain:
    """
    Create a simple question-answering chain
    
    Args:
        llm: The language model instance
    
    Returns:
        LLMChain: Configured chain for Q&A
    """
    prompt = PromptTemplate(
        input_variables=["question"],
        template="""You are a helpful AI assistant. Please provide a clear and concise answer to the following question:

Question: {question}

Answer:"""
    )
    
    chain = LLMChain(
        ll<thinking>
The command to check the Python executable path ran but did not return output here. I will proceed to create a Python script that uses LangChain to connect to a local Llama 3 model. I need to consider that the user has a local Llama 3 model running or accessible locally. The script will use LangChain's LLM interface to connect to the local model. I will create a basic script that demonstrates this connection.

I will create a file named "llama3_langchain.py" with the script content.
</thinking>

<create_file>
<path>llama3_langchain.py</path>
<content>
from langchain.llms import LlamaCpp

def main():
    # Path to the local Llama 3 model binary or shared library
    model_path = "path/to/your/llama3/model.bin"

    # Initialize the LlamaCpp LLM with the local model
    llm = LlamaCpp(model_path=model_path)

    # Example prompt
    prompt = "Hello, how can I use LangChain with Llama 3?"

    # Generate response
    response = llm(prompt)

    print("Response from Llama 3 model:")
    print(response)

if __name__ == "__main__":
    main()
