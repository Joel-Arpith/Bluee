import os
import json
import glob
from agents import (
    agent1_condition_extractor,
    agent2_scenario_expander,
    agent3_failure_injector,
    agent4_response_structurer,
    agent5_quality_validator
)
from normalize_dataset import call_normalizer

DATASET_FILE = '/Users/joelarpith/Documents/Bluee/LAYER_1/layer_1_full_dataset.json'
MD_BASE_DIR = '/Users/joelarpith/Documents/Bluee/LAYER_1'

def read_md_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def save_sample(sample):
    if not os.path.exists(DATASET_FILE):
        dataset = []
    else:
        with open(DATASET_FILE, 'r') as f:
            try:
                dataset = json.load(f)
            except json.JSONDecodeError:
                dataset = []
    
    dataset.append(sample)
    with open(DATASET_FILE, 'w') as f:
        json.dump(dataset, f, indent=2)

def process_single_md(md_path):
    print(f"\n[{md_path}] Processing file...")
    md_content = read_md_file(md_path)
    
    # AGENT 1
    blocks = agent1_condition_extractor(md_content)
    if not blocks:
        print("  - Agent 1 extracted no blocks.")
        return
        
    print(f"  + Agent 1 extracted {len(blocks)} condition blocks.")
    
    for block in blocks:
        # AGENT 2
        variations = agent2_scenario_expander(block)
        if not variations:
            print("  - Agent 2 generated no variations.")
            continue
            
        print(f"  + Agent 2 generated {len(variations)} variations.")
        
        # AGENT 3
        # Pick the Base case (or the first one) to distort
        base_case = variations[0] if len(variations) > 0 else None
        if base_case:
            distorted = agent3_failure_injector(base_case, block)
            if distorted:
                print("  + Agent 3 generated 1 distortion trap.")
                variations.append(distorted)
        
        # Process all variations
        for state in variations:
            # AGENT 4
            response_json = agent4_response_structurer(state, block)
            if not response_json:
                print("  - Agent 4 failed to structure response.")
                continue
                
            # Formatting sample
            instruction = "Analyze the market state and determine regime and bias."
            
            # AGENT 5
            validation = agent5_quality_validator(instruction, state, response_json, original_md=md_content)
            
            if validation and validation.get("status") == "approved":
                print("  + Agent 5 APPROVED sample.")
                
                final_sample = {
                    "instruction": instruction,
                    "input": state,
                    "response": response_json
                }
                
                print("  + Running normalizer...")
                normalized_sample = call_normalizer(final_sample)
                if normalized_sample:
                    final_sample = normalized_sample
                
                save_sample(final_sample)
                import sys
                print("\n=== UNIQUE_SAMPLE_BOUNDARY ===")
                print(json.dumps(final_sample, indent=2))
                print("=== UNIQUE_SAMPLE_BOUNDARY ===\n")
                sys.exit(0)
            else:
                reason = validation.get('reason', 'Unknown reason') if validation else "API Failure"
                print(f"  - Agent 5 REJECTED sample: {reason}")

def main(test_mode=False):
    search_pattern = os.path.join(MD_BASE_DIR, "**", "*.md")
    md_files = glob.glob(search_pattern, recursive=True)
    
    # Filter out files like README.md or anything not in our concept folders if desired.
    md_files = [f for f in md_files if 'A_LIQUIDITY_CONCEPTS' in f or 'B_VOLATILITY_CONCEPTS' in f or 'C_STRUCTURAL_CONCEPTS' in f]
    md_files = [f for f in md_files if 'README' not in f and 'task.md' not in f and 'implementation_plan.md' not in f]
    
    print(f"Found {len(md_files)} potential MD files.")
    
    if test_mode and md_files:
        md_files = [md_files[0]]
        print(f"TEST MODE: Only running 1 file: {md_files[0]}")
    
    for mf in md_files:
        try:
            process_single_md(mf)
        except Exception as e:
            print(f"Error processing {mf}: {e}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true', help="Run on a single file for testing.")
    args = parser.parse_args()
    
    print("Starting Layer 1 Dataset Factory...")
    main(test_mode=args.test)
