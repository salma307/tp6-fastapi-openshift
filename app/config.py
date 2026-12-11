import os

# Lu au démarrage du conteneur : fourni par la ConfigMap fastapi-config (Terraform)
APP_NAME = os.getenv("APP_NAME", "fastapi-starter")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
