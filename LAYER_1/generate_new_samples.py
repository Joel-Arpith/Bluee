import json
import re
import ast

matrix_path = '/Users/joelarpith/Documents/Bluee/LAYER_1/concept_expansion_matrix_new.json'
dataset_path = '/Users/joelarpith/Documents/Bluee/LAYER_1/layer_1_full_dataset.json'

PROMPTS = {
    "Definition": "Define the concept of '{}'.",
    "Identification": "How do you visually identify '{}' on a chart?",
    "Role": "What is the structural role or function of '{}'?",
    "Invalidation": "What conditions invalidate the setup of '{}'?",
    "Psych_Trap": "Describe the common psychological trap associated with '{}'.",
    "Trend_Context": "How does '{}' behave differently in a Strong Trend?",
    "Range_Context": "How does '{}' behave inside a Trading Range?",
    "Volatility_Interaction": "How does Volatility align or conflict with '{}'?"
}

def load_json_with_comments(path):
    with open(path, 'r') as f:
        content = f.read()
    # Remove single line comments
    content = re.sub(r'//.*', '', content)
    # Remove multi-line comments
    content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
    return ast.literal_eval(content)

try:
    print(f"Loading matrix from {matrix_path}...")
    matrix = load_json_with_comments(matrix_path)
    
    new_samples = []
    
    print("Generating samples...")
    for concept, dimensions in matrix.items():
        for dim_key, response_text in dimensions.items():
            if dim_key in PROMPTS:
                instruction = PROMPTS[dim_key].format(concept)
                new_samples.append({
                    "instruction": instruction,
                    "response": response_text
                })
    
    print(f"Generated {len(new_samples)} new samples.")
    
    print(f"Loading existing dataset from {dataset_path}...")
    with open(dataset_path, 'r') as f:
        existing_dataset = json.load(f)
        
    print(f"Existing dataset size: {len(existing_dataset)}")
    
    # Append - checking for exact duplicates to be safe, although likelihood is low with new concepts
    # Using a set of tuples for faster lookup
    existing_pairs = set((item['instruction'], item['response']) for item in existing_dataset)
    
    added_count = 0
    for sample in new_samples:
        pair = (sample['instruction'], sample['response'])
        if pair not in existing_pairs:
            existing_dataset.append(sample)
            added_count += 1
            
    print(f"Added {added_count} unique samples.")
    print(f"New dataset size: {len(existing_dataset)}")
    
    with open(dataset_path, 'w') as f:
        json.dump(existing_dataset, f, indent=4)
        
    print("Write complete.")

except Exception as e:
    print(f"Error: {e}")
