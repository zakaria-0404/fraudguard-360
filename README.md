# FraudGuard-360

> Système de détection de fraude bancaire temps réel combinant ML classique (XGBoost), Deep Learning (Autoencoder) et Graph Neural Networks.

**Projet de Fin d'Études — Master Big Data & AI** · École Supérieure de Technologie FBS · Université Sultan Moulay Slimane · 2025-2026

---

## Vue d'ensemble

FraudGuard-360 détecte les transactions frauduleuses en combinant trois approches complémentaires :

- **XGBoost** pour les patterns connus (90% du trafic)
- **Autoencoder** pour les anomalies inconnues (fraudes nouvelles)
- **Graph Neural Network** pour détecter les réseaux organisés de fraudeurs

Le tout est orchestré par un pipeline Big Data temps réel (Kafka + Spark Streaming) et accessible via API FastAPI + Dashboard Streamlit avec explications SHAP.

## Architecture

```
[Transactions] --> [Kafka] --> [Spark Streaming] --> [3 Models Ensemble]
                                                             |
                                                             v
                                               [SHAP Explainer] --> [API + Dashboard]
                                                             |
                                                             v
                                       [MongoDB + Redis + PostgreSQL]
```

## Stack technique

| Couche | Technologies |
|---|---|
| **Ingestion** | Apache Kafka, Docker |
| **Traitement** | Apache Spark, PySpark |
| **ML/DL** | XGBoost, PyTorch, PyTorch Geometric |
| **Tracking** | MLflow, Optuna |
| **Explicabilité** | SHAP, LIME |
| **Stockage** | MongoDB, Redis, PostgreSQL |
| **API** | FastAPI, Pydantic |
| **Dashboard** | Streamlit, Plotly, PyVis |
| **Déploiement** | Docker, docker-compose |

## Installation

### Prérequis

- Python 3.10+
- Compte Kaggle avec API token
- Google Colab (recommandé pour développement) ou GPU local
- Docker + Docker Compose (phase 4+)

### Setup rapide

```bash
# 1. Cloner le repo
git clone https://github.com/TON_USERNAME/fraudguard-360.git
cd fraudguard-360

# 2. Créer environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate    # Windows

# 3. Installer dépendances
pip install -r requirements.txt

# 4. Configurer Kaggle API
# Placer kaggle.json dans ~/.kaggle/
mkdir -p ~/.kaggle
cp kaggle.json ~/.kaggle/
chmod 600 ~/.kaggle/kaggle.json

# 5. Télécharger les données
python src/download_data.py
```

### Setup Google Colab (recommandé pour dev)

Ouvrir `notebooks/01_setup.ipynb` dans Colab et exécuter toutes les cellules.

## Structure du projet

```
fraudguard-360/
├── notebooks/          # Jupyter notebooks (exploration, expériences)
│   ├── 01_setup.ipynb
│   ├── 02_eda.ipynb
│   └── ...
├── src/                # Code Python réutilisable
│   ├── preprocessing.py
│   ├── models/
│   ├── pipeline/
│   └── utils/
├── data/               # Données (non versionnées)
│   ├── raw/            # Données brutes Kaggle
│   ├── processed/      # Après preprocessing
│   └── external/       # Datasets complémentaires
├── models/             # Modèles entraînés (.pkl, .pt)
├── reports/            # Rapports et figures
│   └── figures/
├── docs/               # Documentation (rapport PFE)
├── tests/              # Tests unitaires pytest
├── configs/            # Fichiers YAML de config
├── requirements.txt
├── .gitignore
└── README.md
```

## Roadmap (26 semaines)

| Phase | Semaines | Objectif |
|---|---|---|
| 1 · Fondations | 1-4 | EDA + XGBoost baseline (PR-AUC ≥ 0.90) |
| 2 · Deep Learning | 5-8 | Autoencoder + première ensemble |
| 3 · GNN | 9-13 | Graph Neural Network + ensemble final |
| 4 · Big Data | 14-18 | Pipeline Kafka + Spark Streaming |
| 5 · Produit | 19-23 | API + Dashboard + SHAP + Docker |
| 6 · Livraison | 24-26 | Rapport + Soutenance |

## Datasets utilisés

Tous publics sur Kaggle :

- **IEEE-CIS Fraud Detection** (590k transactions, 433 features) — Dataset principal
- **Credit Card Fraud Detection** (284k transactions) — Validation cross-dataset
- **PaySim Mobile Money** (6M transactions) — Test scalabilité
- **Elliptic Bitcoin Dataset** (203k noeuds en graphe) — Entraînement GNN

## Métriques de performance cibles

- PR-AUC ensemble : ≥ 0.95
- Latence API : < 100 ms
- Throughput pipeline : ≥ 10 000 tx/sec
- Explication SHAP pour chaque alerte

## Auteur

**Zachary** — Étudiant Master Big Data & AI
Encadrant : Mr. Faouzi
Année universitaire : 2025-2026

## Licence

MIT License — voir [LICENSE](LICENSE)
