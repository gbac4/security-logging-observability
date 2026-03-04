# Logging & Observability Project

This project is designed to help understand and practice **logging** and **observability** in an application.

## Project Overview

This project demonstrates the full cycle of logging in a simple Python-based environment. It includes:

- **Log Generation**: `generate-logs.py` creates synthetic logs to simulate an application workflow.
- **Analysis & Validation**: `check_JSON.py`, `check_distribution.py`, and `check_pii.py` verify log quality, data distribution, and potential sensitive information (PII).
- **Security & Compliance**: `check_pii.py` shows how to detect and protect sensitive data in logs.
- **Hands-on Observability**: `docker-compose.yml` can simulate a full stack with Kafka, Elasticsearch, and Kibana for real-time log visualization.

## Installation

1. Clone the project:
```bash
git clone https://github.com/gbac4/security-logging-observability.git
cd security-logging-observability