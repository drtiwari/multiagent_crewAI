"""
src/llm.py

This module contains centralized functions to initialize and configure 
the language models used by the agents.
"""

from crewai import LLM
import litellm

# Define a custom callback to trace token usage for every LLM call
def trace_token_usage(kwargs, completion_response, start_time, end_time):
    try:
        usage = completion_response.get("usage", {})
        prompt_tokens = usage.get("prompt_tokens", 0)
        total_tokens = usage.get("total_tokens", 0)
        
        print(f"\n\033[93m[LLM TRACE] Prompt Tokens: {prompt_tokens} | Total Tokens: {total_tokens}\033[0m")
        
        # Check if approaching context limit (8192)
        if prompt_tokens > 7500:
            print(f"\033[91m[WARNING] Context size is dangerously close to overflowing! ({prompt_tokens}/8192 tokens)\033[0m\n")
    except Exception:
        pass

# Register the callback globally for LiteLLM
litellm.success_callback = [trace_token_usage]

# model_name = "qwen2.5:7b"
model_name = "qwen3:4b-thinking-2507-q4_K_M"
ctx_length = 8192

def get_default_llm() -> LLM:
    """
    Initializes and returns the default LLM instance pointing to the local Ollama service.

    Returns:
        LLM: The configured CrewAI LLM instance using model_name.
    """
    return LLM(
        model=f"ollama/{model_name}",
        base_url="http://localhost:11434",
        stream=True
    )
