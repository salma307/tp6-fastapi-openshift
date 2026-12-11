terraform {
  required_version = ">= 1.9.0"

  # State persistant (partie 5.6) : rangé dans un Secret de votre projet OpenShift.
  # Le namespace est fourni par la variable d'environnement KUBE_NAMESPACE.
  backend "kubernetes" {
    secret_suffix = "fastapi-state"
    config_path   = "~/.kube/config"
  }

  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.33"
    }
  }
}

provider "kubernetes" {
  # Pas de config_context : on utilise le contexte courant du kubeconfig (celui de Salma)
  config_path = "~/.kube/config"
  insecure    = true
}

variable "namespace_name" {
  description = "Existing OpenShift Developer Sandbox namespace"
  type        = string
  # Fourni par le workflow via TF_VAR_namespace_name
}

resource "kubernetes_config_map" "app_config" {
  metadata {
    name      = "fastapi-config"
    namespace = var.namespace_name
  }

  data = {
    APP_NAME    = "fastapi-starter"
    ENVIRONMENT = "production"
  }
}
