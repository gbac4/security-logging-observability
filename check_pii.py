import json
import re

patterns = {
    'email': re.compile(r'@'),
    'phone': re.compile(r'(\+?\d[-.\s]?){10,}'),
    'real_ip': re.compile(r'^(?!192\.0\.2\.)\d+\.\d+\.\d+\.\d+$')
}

found = False
with open('logs.jsonl', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f):
        log = json.loads(line)
        
        # Vérification IP
        ip = log.get('ip_address', '')
        if ip and not ip.startswith('192.0.2.'):
            print(f"Ligne {i+1} : IP suspecte {ip}")
            found = True
        
        # Vérification message pour email
        msg = log.get('message', '')
        if patterns['email'].search(msg):
            print(f"Ligne {i+1} : possible email dans message : {msg}")
            found = True
        
        # Vérification téléphone
        if patterns['phone'].search(msg):
            print(f"Ligne {i+1} : possible téléphone dans message : {msg}")
            found = True

if not found:
    print("Aucune information personnelle détectée. Le jeu de données est conforme.")