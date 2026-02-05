import os
import json

ROOT = "files"
INDEX = []

for root, _, files in os.walk(ROOT):
    for f in files:
        path = os.path.join(root, f)
        INDEX.append({
            "name": f,
            "path": path,
            "type": f.split(".")[-1]
        })

with open("index.json", "w") as f:
    json.dump(INDEX, f, indent=2)

print("Indexed", len(INDEX), "files.")
