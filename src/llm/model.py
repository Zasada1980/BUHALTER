"""
LLM Model Interface
Interface to Ollama for generating responses.
"""

import requests
from typing import List, Dict
import os


class OllamaModel:
    """Interface to Ollama LLM."""
    
    def __init__(
        self,
        base_url: str = "http://localhost:11434",
        model_name: str = "mistral"
    ):
        """
        Initialize Ollama model interface.
        
        Args:
            base_url: Base URL for Ollama API
            model_name: Name of the model to use
        """
        self.base_url = base_url
        self.model_name = model_name
        
    def generate(
        self,
        prompt: str,
        system_prompt: str = None,
        temperature: float = 0.7,
        max_tokens: int = 1000
    ) -> str:
        """
        Generate response from the LLM.
        
        Args:
            prompt: User prompt
            system_prompt: Optional system prompt
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            
        Returns:
            Generated response text
        """
        url = f"{self.base_url}/api/generate"
        
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "system": system_prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }
        
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            result = response.json()
            return result.get('response', '')
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return f"Ошибка: {str(e)}"
    
    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7
    ) -> str:
        """
        Chat with the model using conversation history.
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            temperature: Sampling temperature
            
        Returns:
            Generated response
        """
        url = f"{self.base_url}/api/chat"
        
        payload = {
            "model": self.model_name,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature
            }
        }
        
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            result = response.json()
            return result.get('message', {}).get('content', '')
            
        except Exception as e:
            print(f"Error in chat: {e}")
            return f"Ошибка: {str(e)}"


if __name__ == "__main__":
    # Test connection to Ollama
    model = OllamaModel()
    response = model.generate("Test prompt")
    print(f"Model response: {response[:100]}...")
