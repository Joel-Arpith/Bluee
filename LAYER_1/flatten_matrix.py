import json

import re

matrix_path = '/Users/joelarpith/.gemini/antigravity/brain/4c7d2289-ac4a-454d-998d-c1f49f1b0faa/concept_expansion_matrix.json'
output_path = '/Users/joelarpith/.gemini/antigravity/brain/4c7d2289-ac4a-454d-998d-c1f49f1b0faa/layer_1_generated_final.json'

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

import ast

def load_json_with_comments(path):
    with open(path, 'r') as f:
        content = f.read()
    # Remove single line comments
    content = re.sub(r'//.*', '', content)
    # Remove multi-line comments
    content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
    return ast.literal_eval(content)

try:
    matrix = load_json_with_comments(matrix_path)

    dataset = []

    for concept, dimensions in matrix.items():
        for dim_key, response_text in dimensions.items():
            if dim_key in PROMPTS:
                instruction = PROMPTS[dim_key].format(concept)
                dataset.append({
                    "instruction": instruction,
                    "response": response_text
                })

    with open(output_path, 'w') as f:
        json.dump(dataset, f, indent=4)

    print(f"Successfully generated {len(dataset)} samples from {len(matrix)} concepts.")

except Exception as e:
    print(f"Error: {e}")
