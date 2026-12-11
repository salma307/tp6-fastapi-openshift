# TP6 – Déploiement continu d'une API FastAPI sur OpenShift

Réalisé par **Salma Hafid**.

Pipeline : `git push` → CI (lint/tests, docker build, terraform validate, kubeconform) → CD (Docker Hub → Terraform → OpenShift).

Endpoints : `/`, `/health`, `/medicine`, `/docs`.
