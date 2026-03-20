import json
import time
import re
import requests
from config import (
    AGENT_1_PROMPT,
    AGENT_2_PROMPT,
    AGENT_3_PROMPT,
    AGENT_4_PROMPT,
    AGENT_5_PROMPT
)

# Use Ollama locally running model over REST API
OLLAMA_URL = 'http://localhost:11434/api/generate'
MODEL_NAME = 'qwen2.5'

# Persistent HTTP session for speed over 1k calls
session = requests.Session()

def extract_json(text):
    """Robustly extracts JSON from an LLM response even if wrapped in markdown code blocks."""
    match = re.search(r'```(?:json)?(.*?)```', text, re.DOTALL)
    if match:
        text = match.group(1)
    
    text = text.strip()
    try:
        return json.loads(text)
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        print(f"Raw text snippet: {text[:200]}...")
        return None

def call_llm(system_instruction, prompt, temperature=0.3):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "system": system_instruction,
        "stream": False,
        "options": {
            "temperature": temperature,
            "top_p": 0.85,
            "repeat_penalty": 1.1,
            "num_predict": 4096
        }
    }
    try:
        response = session.post(OLLAMA_URL, json=payload, timeout=600)
        response.raise_for_status()
        return response.json().get("response", "")
    except Exception as e:
        print(f"Local LLM Call failed: {e}")
        time.sleep(2) # short backoff
        return None

def agent1_condition_extractor(md_content):
    prompt = f"Extract conditions from this MD content:\n\n{md_content}"
    res = call_llm(AGENT_1_PROMPT, prompt, temperature=0.2)
    return extract_json(res) if res else None

def agent2_scenario_expander(condition_block):
    prompt = f"Condition Block:\n{json.dumps(condition_block, indent=2)}\n\nGenerate the 5 variations as requested."
    res = call_llm(AGENT_2_PROMPT, prompt, temperature=0.3)
    return extract_json(res) if res else None

def agent3_failure_injector(market_state, condition_block):
    prompt = f"Original Condition Block:\n{json.dumps(condition_block, indent=2)}\n\nMarket State to distort:\n{json.dumps(market_state, indent=2)}"
    res = call_llm(AGENT_3_PROMPT, prompt, temperature=0.3)
    return extract_json(res) if res else None

def agent4_response_structurer(market_state, condition_block):
    prompt = f"Condition Logic:\n{json.dumps(condition_block, indent=2)}\n\nMarket State Input:\n{json.dumps(market_state, indent=2)}\n\nAnalyze this state and provide the structured response."
    res = call_llm(AGENT_4_PROMPT, prompt, temperature=0.3)
    return extract_json(res) if res else None

def agent5_quality_validator(instruction, market_state, response_json, original_md=""):
    sample = {
        "instruction": instruction,
        "input": market_state,
        "response": response_json,
        "original_md_text_for_comparison": original_md[:1000]
    }
    prompt = f"Validate this sample:\n\n{json.dumps(sample, indent=2)}"
    res = call_llm(AGENT_5_PROMPT, prompt, temperature=0.1)
    return extract_json(res) if res else {"status": "rejected", "reason": "Failed to parse validator output"}
