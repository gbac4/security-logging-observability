#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Générateur de logs synthétiques pour NexGenKlick
Conforme au schéma du livrable semaine 2
"""

import json
import random
from datetime import datetime, timedelta
from faker import Faker

# Initialisation de Faker (pas de seed pour des variations à chaque exécution)
fake = Faker()

# ------------------------------------------------------------
# PARAMÈTRES MODIFIABLES
# ------------------------------------------------------------
TOTAL_LOGS = 1_000_000          # Nombre total de logs
OUTPUT_FILE = "logs.jsonl"      # Fichier de sortie

# Fenêtre temporelle : 7 jours (1-8 mars 2026)
START_DATE = datetime(2026, 3, 1, 0, 0, 0)
END_DATE = datetime(2026, 3, 8, 0, 0, 0)

# ------------------------------------------------------------
# DÉFINITION DES TYPES DE LOGS
# ------------------------------------------------------------
LOG_TYPES = [
    {
        "name": "application",
        "weight": 60,
        "actions": ["login", "view_course", "complete_certificate", "search_jobs", "logout"],
        "roles": ["student", "educator", "employer", "admin"],
        "resources": [None, "course_123", "certificate_456", "job_789"],
        "status_success_rate": 0.95,
        "specific_fields": {}
    },
    {
        "name": "db_access",
        "weight": 15,
        "actions": ["SELECT", "INSERT", "UPDATE", "DELETE"],
        "roles": ["student", "educator", "employer", "admin"],
        "resources": ["users", "enrollments", "courses", "certificates"],
        "status_success_rate": 0.98,
        "specific_fields": {
            "rows_affected": lambda: random.randint(1, 100)
        }
    },
    {
        "name": "media_access",
        "weight": 15,
        "actions": ["download_video", "upload_image", "stream_lesson", "download_document"],
        "roles": ["student", "educator", "employer"],
        "resources": ["video_123", "image_456", "lesson_789", "doc_abc"],
        "status_success_rate": 0.92,
        "specific_fields": {
            "bytes_transferred": lambda: random.randint(10000, 10_000_000)
        }
    },
    {
        "name": "audit",
        "weight": 5,
        "actions": ["permission_change", "content_moderation", "config_update", "user_deletion"],
        "roles": ["admin"],
        "resources": ["role_editor", "course_456", "config_file", "user_123"],
        "status_success_rate": 1.0,
        "specific_fields": {
            "reason": lambda: random.choice(["GDPR request", "policy update", "manual review"])
        }
    },
    {
        "name": "notification",
        "weight": 5,
        "actions": ["email_sent", "sms_sent", "in_app_alert", "push_sent"],
        "roles": ["student", "educator", "employer"],
        "resources": ["course_reminder", "payment_receipt", "job_alert"],
        "status_success_rate": 0.90,
        "specific_fields": {
            "channel": lambda: random.choice(["email", "sms", "in_app", "push"])
        }
    }
]

# Vérification que les poids totalisent 100
total_weight = sum(t["weight"] for t in LOG_TYPES)
assert total_weight == 100, f"Poids total = {total_weight} (doit être 100)"

# ------------------------------------------------------------
# FONCTIONS UTILITAIRES
# ------------------------------------------------------------
def generate_timestamp():
    """Génère un timestamp avec 80% de chances entre 8h et 20h."""
    # Choix du créneau horaire
    if random.random() < 0.8:
        hour = random.randint(8, 19)
    else:
        hour = random.choice(list(range(0,8)) + list(range(20,24)))
    
    # Jour aléatoire dans la fenêtre
    day_offset = random.randint(0, (END_DATE - START_DATE).days - 1)
    date = START_DATE + timedelta(days=day_offset)
    
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    date = date.replace(hour=hour, minute=minute, second=second)
    
    return date.isoformat() + "Z"

def generate_ip():
    """IP dans la plage documentation 192.0.2.0/24."""
    return f"192.0.2.{random.randint(1,254)}"

def generate_user_id():
    return random.randint(1_000_000, 2_000_000)

def generate_message(log):
    """Génère un message lisible à partir des champs du log."""
    msg = f"User {log['user_id']} performed {log['action']}"
    if log.get('resource'):
        msg += f" on {log['resource']}"
    msg += f" with status {log['status']}"
    return msg

# ------------------------------------------------------------
# GÉNÉRATION PRINCIPALE
# ------------------------------------------------------------
def main():
    print(f"Début de la génération de {TOTAL_LOGS} logs...")
    start_time = datetime.now()

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for i in range(TOTAL_LOGS):
            # Sélection du type de log selon les poids
            log_type_def = random.choices(LOG_TYPES, weights=[t['weight'] for t in LOG_TYPES])[0]
            
            # Statut
            status = "success" if random.random() < log_type_def['status_success_rate'] else "error"
            
            # Action
            action = random.choice(log_type_def['actions'])
            
            # Rôle
            role = random.choice(log_type_def['roles'])
            
            # Ressource (80% de chance d'en avoir une)
            if log_type_def['resources'] and random.random() < 0.8:
                resource = random.choice([r for r in log_type_def['resources'] if r is not None])
            else:
                resource = None
            
            # Construction de l'entrée de base
            log_entry = {
                "timestamp": generate_timestamp(),
                "log_type": log_type_def['name'],
                "user_id": generate_user_id(),
                "role": role,
                "action": action,
                "status": status,
                "ip_address": generate_ip(),
                "message": "",
                "metadata": {}
            }
            
            # Ajout des champs spécifiques
            for field, generator in log_type_def.get('specific_fields', {}).items():
                log_entry[field] = generator()
            
            # Ajout de la ressource si présente
            if resource:
                log_entry['resource'] = resource
            
            # Message final
            log_entry['message'] = generate_message(log_entry)
            
            # Écriture dans le fichier
            f.write(json.dumps(log_entry) + '\n')
            
            # Affichage de la progression
            if (i+1) % 100_000 == 0:
                elapsed = datetime.now() - start_time
                print(f"  {i+1} logs générés en {elapsed.total_seconds():.1f} secondes")
    
    end_time = datetime.now()
    duration = end_time - start_time
    print(f"\nGénération terminée en {duration.total_seconds():.2f} secondes.")
    print(f"Fichier sauvegardé : {OUTPUT_FILE}")

if __name__ == "__main__":
    main()