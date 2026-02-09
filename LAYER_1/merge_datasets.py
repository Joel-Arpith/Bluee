import json
import re

master_path = '/Users/joelarpith/.gemini/antigravity/brain/4c7d2289-ac4a-454d-998d-c1f49f1b0faa/layer_1_full_dataset.json'
expansion_path = '/Users/joelarpith/.gemini/antigravity/brain/4c7d2289-ac4a-454d-998d-c1f49f1b0faa/layer_1_generated_final.json'

def load_json_with_comments(path):
    with open(path, 'r') as f:
        content = f.read()
    # Remove single line comments
    content = re.sub(r'//.*', '', content)
    # Remove multi-line comments
    content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
    return json.loads(content)

try:
    master_data = load_json_with_comments(master_path)
    expansion_data = load_json_with_comments(expansion_path)
        
    # Create a set of instructions to avoid duplicates
    existing_instructions = {item['instruction'] for item in master_data}
    
    added_count = 0
    for item in expansion_data:
        if item['instruction'] not in existing_instructions:
            master_data.append(item)
            existing_instructions.add(item['instruction'])
            added_count += 1
            
    with open(master_path, 'w') as f:
        json.dump(master_data, f, indent=4)
        
    print(f"Successfully merged {added_count} new samples. Total samples: {len(master_data)}")
    
except Exception as e:
    print(f"Error: {e}")
