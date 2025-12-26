#!/usr/bin/env python3
"""
Test script to verify Llama 3.2 model connection
"""

import requests
from langchain_community.llms import Ollama

def test_ollama_connection():
    """Test Ollama connection and model availability"""
    print("🔍 Testing Ollama connection...")
    
    try:
        # Check if Ollama is running
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            print("✅ Ollama is running")
            print("📦 Available models:")
            for model in models:
                print(f"  - {model['name']}")
            return models
        else:
            print("❌ Ollama connection failed")
            return []
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama")
        print("💡 Make sure Ollama is running: ollama serve")
        return []
    except Exception as e:
        print(f"❌ Error: {e}")
        return []

def test_model_response(model_name="llama3.2"):
    """Test if a specific model responds"""
    print(f"\n🧪 Testing model: {model_name}")
    
    try:
        llm = Ollama(model=model_name)
        response = llm.invoke("Hello, this is a test. Please respond with 'Model is working!'")
        print("✅ Model response:", response)
        return True
    except Exception as e:
        print(f"❌ Model test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Llama Model Connection Tester")
    print("=" * 40)
    
    # Test Ollama connection
    models = test_ollama_connection()
    
    if models:
        # Test first available model
        model_names = [m['name'] for m in models]
        for model_name in model_names:
            if 'llama' in model_name.lower():
                test_model_response(model_name)
                break
    else:
        print("\n📋 Setup Instructions:")
        print("1. Start Ollama: ollama serve")
        print("2. Install Llama 3.2: ollama pull llama3.2")
        print("3. Verify installation: ollama list")

if __name__ == "__main__":
    main()
