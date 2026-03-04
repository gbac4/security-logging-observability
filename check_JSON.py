import json

with open('logs.jsonl', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        try:
            json.loads(line)
        except json.JSONDecodeError as e:
            print(f"Ligne {i+1} invalide : {e}")
            break
    else:
        print("Toutes les lignes sont des JSON valides.")