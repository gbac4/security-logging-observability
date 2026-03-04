import json
from collections import Counter

# Compteur pour les types de logs
counter = Counter()

# Lecture du fichier ligne par ligne
with open('logs.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        log = json.loads(line)
        counter[log['log_type']] += 1

# Calcul du total
total = sum(counter.values())
print(f"Total de logs analysés : {total}\n")
print("Distribution des types de logs :")
print("-" * 40)

# Affichage trié
for log_type in sorted(counter.keys()):
    count = counter[log_type]
    pourcentage = (count / total) * 100
    print(f"{log_type:15} : {count:7} ({pourcentage:.2f}%)")

# Comparaison avec les objectifs
print("\nComparaison avec les objectifs :")
print("-" * 40)
objectifs = {
    'application': 60.0,
    'db_access': 15.0,
    'media_access': 15.0,
    'audit': 5.0,
    'notification': 5.0
}
for log_type, obj_pct in objectifs.items():
    actual_pct = (counter.get(log_type, 0) / total) * 100
    ecart = actual_pct - obj_pct
    print(f"{log_type:15} : objectif {obj_pct:5.1f}% → réel {actual_pct:5.2f}% (écart {ecart:+.2f}%)")