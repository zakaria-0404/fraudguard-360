# FraudGuard-360 · Note de cadrage PFE

**À remettre à l'encadrant en fin de semaine 1**

---

## 1. Contexte et problématique

### 1.1 Le problème

La fraude bancaire représente un enjeu financier majeur à l'échelle mondiale, avec des pertes dépassant les 40 milliards de dollars annuels selon les rapports Nilson. Les systèmes traditionnels de détection présentent trois limitations critiques :

- **Latence élevée** : détection souvent effectuée après coup, en batch
- **Taux élevé de faux positifs** : blocage de transactions légitimes → insatisfaction client
- **Incapacité à détecter les réseaux organisés** : les approches individuelles ignorent les patterns collectifs

Dans le contexte marocain, avec la croissance rapide des paiements électroniques (CMI, M-Pay, applications bancaires mobiles), les banques ont un besoin croissant de systèmes de détection intelligents, explicables et conformes aux réglementations (notamment la loi 09-08 sur la protection des données personnelles).

### 1.2 La question de recherche

**Comment concevoir un système de détection de fraude bancaire qui combine plusieurs approches d'intelligence artificielle (ML classique, deep learning non supervisé, analyse de graphes) dans une architecture Big Data temps réel, tout en garantissant l'explicabilité des décisions pour satisfaire aux exigences réglementaires et opérationnelles ?**

## 2. État de l'art (synthèse)

### 2.1 Approches classiques

Les approches de détection de fraude se répartissent historiquement en :
- **Règles métier** (systèmes experts) : simples mais rigides
- **Modèles supervisés** : Logistic Regression, Random Forest, Gradient Boosting
- **Détection d'anomalies** : Isolation Forest, Local Outlier Factor

Les méthodes de gradient boosting (XGBoost, LightGBM) dominent actuellement les compétitions Kaggle sur ce domaine.

### 2.2 Approches récentes (Deep Learning)

- **Autoencoders** pour la détection d'anomalies non supervisée
- **LSTM** pour la modélisation séquentielle des transactions
- **Graph Neural Networks** (GCN, GraphSAGE, GAT) pour la détection de réseaux frauduleux

Les travaux récents (Weber et al. 2019 sur Elliptic Dataset, van Belle et al. 2022) montrent la supériorité des approches GNN pour la détection de fraude collusive.

### 2.3 Limites identifiées

La littérature met l'accent sur l'accuracy brute, au détriment de :
- La **scalabilité temps réel** sur des flux à haut débit
- L'**explicabilité** des décisions (crucial pour RGPD / directive IA EU)
- L'**intégration** de plusieurs paradigmes dans un système unifié

## 3. Objectifs et contributions visées

### 3.1 Objectif principal

Concevoir, implémenter et évaluer un système hybride de détection de fraude combinant trois familles de modèles complémentaires, déployé dans une architecture Big Data temps réel avec explicabilité intégrée.

### 3.2 Objectifs spécifiques

1. **Modélisation** : développer et comparer trois modèles (XGBoost, Autoencoder, GNN) puis les combiner par stacking
2. **Architecture** : concevoir un pipeline Kafka + Spark Streaming capable de traiter ≥ 10 000 transactions/seconde
3. **Explicabilité** : intégrer SHAP pour fournir une explication humaine pour chaque alerte
4. **Produit** : livrer une API et un dashboard utilisable en conditions réelles

### 3.3 Contributions attendues

- **Contribution méthodologique** : benchmark rigoureux de l'apport de chaque modèle dans un ensemble hybride, avec tests de significativité
- **Contribution technique** : architecture de référence réutilisable pour les banques marocaines
- **Contribution académique** : article court soumis à une conférence (AICCSA, ACML ou similaire)

## 4. Méthodologie

Le projet suit la méthodologie **CRISP-DM** (Cross-Industry Standard Process for Data Mining), adaptée aux spécificités Big Data :

1. **Business Understanding** (sem 1) : définition des KPIs et contraintes
2. **Data Understanding** (sem 2) : EDA approfondi
3. **Data Preparation** (sem 3) : preprocessing, feature engineering, splitting temporel
4. **Modeling** (sem 4-13) : du simple au complexe, chaque ajout justifié
5. **Evaluation** (continu) : PR-AUC, tests statistiques, analyse d'erreurs
6. **Deployment** (sem 14-23) : pipeline temps réel, API, dashboard

### 4.1 Principes méthodologiques

- **Reproductibilité** : seeds fixées, MLflow pour tracking, DVC pour versioning données
- **Honnêteté intellectuelle** : split strictement temporel, zéro data leakage
- **Progression incrémentale** : MVP fonctionnel dès la semaine 4, amélioration continue

## 5. Ressources et contraintes

### 5.1 Données

**Datasets publics Kaggle** (aucune dépendance envers une entreprise) :
- IEEE-CIS Fraud Detection : 590 540 transactions, 433 features (dataset principal)
- Credit Card Fraud Detection (ULB) : 284 807 transactions (validation)
- PaySim Mobile Money : 6.3M transactions (test scalabilité)
- Elliptic Bitcoin Dataset : 203 769 nœuds en graphe (entraînement GNN)

### 5.2 Ressources techniques

- **Compute** : Google Colab (GPU T4 gratuit) + Kaggle Kernels
- **Stockage** : Google Drive (développement) + Docker volumes (déploiement)
- **Versioning** : GitHub + MLflow
- **Budget** : 0 MAD (tout gratuit)

### 5.3 Contraintes

- 10 à 15 heures de travail par semaine (compatible études en parallèle)
- Pas de GPU local → dépendance à la disponibilité Colab
- Échéance ferme : soutenance prévue fin semaine 26

## 6. Planning global

| Phase | Semaines | Objectif | Livrable clé |
|---|---|---|---|
| 1 · Fondations | 1-4 | EDA + XGBoost baseline | PR-AUC ≥ 0.90 |
| 2 · Deep Learning | 5-8 | Autoencoder + ensemble | Comparaison documentée |
| 3 · GNN | 9-13 | Graph Neural Network | PR-AUC ≥ 0.95 |
| 4 · Big Data | 14-18 | Pipeline Kafka + Spark | 10k+ tx/sec |
| 5 · Produit | 19-23 | API + Dashboard + SHAP | Démo end-to-end |
| 6 · Livraison | 24-26 | Rapport + Soutenance | Document final |

## 7. Critères de succès

Le projet sera considéré comme réussi si :

1. L'ensemble des 3 modèles atteint PR-AUC ≥ 0.95 sur le test set IEEE-CIS
2. Le pipeline Kafka + Spark traite ≥ 10 000 transactions/seconde en local
3. L'API répond en moins de 100 ms (P95) pour une requête de scoring
4. Chaque alerte est accompagnée d'une explication SHAP lisible
5. Le code est reproductible : toute personne clonant le repo peut reproduire les résultats principaux
6. Le rapport (60-80 pages) et la soutenance (20 + 15 + 15 min) sont livrés dans les délais

## 8. Risques identifiés et mitigation

| Risque | Impact | Mitigation |
|---|---|---|
| Colab timeout / déconnexion | Moyen | Checkpoints fréquents, session Drive |
| GNN ne converge pas | Élevé | Plan B : features graphe + XGBoost |
| Kafka/Spark trop complexe | Élevé | Plan B : Pandas streaming simulé |
| Retard sur un jalon | Moyen | Buffer 8% du temps total, priorisation |
| Divergence avec encadrant | Faible | Réunion hebdomadaire obligatoire |

## 9. Validation

**Étudiant :** Zachary
**Signature :** _________________ Date : _______

**Encadrant :** Mr. Faouzi
**Signature :** _________________ Date : _______

**Remarques / ajustements demandés :**

_______________________________________________________________________
_______________________________________________________________________
_______________________________________________________________________
_______________________________________________________________________
