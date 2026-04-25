#!/usr/bin/env python3
"""
Utility to list available Groq models and test the API connection.
"""
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

def list_groq_models():
    """List available Groq models."""
    api_key = os.getenv("GROQ_API_KEY")
    
    if not api_key:
        print("Error: GROQ_API_KEY not found in .env file")
        return
    
    try:
        client = Groq(api_key=api_key)
        models = client.models.list()
        
        print("Available Groq Models:")
        print("-" * 50)
        for model in models.data:
            print(f"  - {model.id}")
        print("-" * 50)
        print(f"\nTotal models available: {len(models.data)}")
        print("\nUpdate config.yaml with one of these model IDs in the 'groq_model' field.")
        
    except Exception as e:
        print(f"Error connecting to Groq API: {e}")
        print("Make sure your GROQ_API_KEY is valid in .env file")

if __name__ == "__main__":
    list_groq_models()