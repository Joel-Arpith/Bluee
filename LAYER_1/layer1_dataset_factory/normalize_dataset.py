import json
import time
import requests
from agents import extract_json
from config import AGENT_NORMALIZER_PROMPT

OLLAMA_URL = 'http://localhost:11434/api/generate'
MODEL_NAME = 'qwen2.5'
DATASET_FILE = '/Users/joelarpith/Documents/Bluee/LAYER_1/layer_1_full_dataset.json'
NORMALIZED_FILE = '/Users/joelarpith/Documents/Bluee/LAYER_1/layer_1_full_dataset_normalized.json'

session = requests.Session()

def call_normalizer(sample, temperature=0.1):
    payload = {
        "model": MODEL_NAME,
        "prompt": json.dumps(sample, indent=2),
        "system": AGENT_NORMALIZER_PROMPT,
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
        res_text = response.json().get("response", "")
        # The prompt says return corrected full training entry in the same JSON structure.
        return extract_json(res_text)
    except Exception as e:
        print(f"Local LLM Call failed: {e}")
        time.sleep(2)
        return None

def main():
    with open(DATASET_FILE, 'r') as f:
        dataset = json.load(f)
    
    normalized_dataset = []
    total = len(dataset)
    print(f"Normalizing {total} samples...")
    
    for i, sample in enumerate(dataset):
        # We only normalize complex structural samples that have 'input' with htf_context
        if "input" in sample and isinstance(sample["input"], dict):
            print(f"[{i+1}/{total}] Normalizing complex sample...")
            normalized = call_normalizer(sample)
            if normalized:
                normalized_dataset.append(normalized)
            else:
                print(f"Failed to normalize sample {i+1}, retaining original temporarily.")
                normalized_dataset.append(sample)
        else:
            normalized_dataset.append(sample)
            
    with open(NORMALIZED_FILE, 'w') as f:
        json.dump(normalized_dataset, f, indent=2)
        
    print(f"Normalization complete. Saved to {NORMALIZED_FILE}")

if __name__ == "__main__":
    main()
