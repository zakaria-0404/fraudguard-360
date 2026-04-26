# Journal de bord · FraudGuard-360

> Ce journal est **essentiel**. Il deviendra la matière première de ton rapport final. Écris-y chaque vendredi ce que tu as fait, ce qui a marché, ce qui a échoué, et pourquoi.

---

## Comment utiliser ce journal

Chaque semaine, ajouter une entrée avec :
- Ce que j'ai fait (facts)
- Ce qui a marché (insights)
- Ce qui a bloqué (problèmes + solutions)
- Ce que je prévois pour la semaine suivante
- Questions pour l'encadrant

---

## Semaine 1 · [DATE]

### Ce que j'ai fait
- [ ] Setup environnement Colab + Drive
- [ ] Création du repo GitHub avec structure de dossiers
- [ ] Configuration API Kaggle
- [ ] Téléchargement dataset IEEE-CIS (1.2 Go)
- [ ] Premier EDA rapide dans `notebooks/01_setup.ipynb`
- [ ] Rédaction de la note de cadrage PFE

### Ce qui a marché

*À remplir*

### Ce qui a bloqué

*À remplir*

### Insights clés sur les données
- Déséquilibre classes : __ % de fraudes
- Valeurs manquantes : __ % colonnes avec > 50% manquant
- Durée couverte par le dataset : __ jours
- Autre : ...

### Pour la semaine 2
- [ ] EDA approfondi (analyse bivariée, corrélations)
- [ ] Analyse des features catégorielles
- [ ] Documentation de 10 insights forts

### Questions pour l'encadrant
1.
2.
3.

---

## Template pour les semaines suivantes

### Semaine N · [DATE]

**Heures travaillées :** __ h
**Jalon visé :** ____________

### Ce que j'ai fait
-

### Ce qui a marché
-

### Ce qui a bloqué
-

### Métriques cette semaine
| Métrique | Valeur | Commentaire |
|---|---|---|
| PR-AUC | | |
| ROC-AUC | | |
| Latence inférence | | |

### Décisions techniques prises
-

### Pour la semaine prochaine
- [ ]
- [ ]

### Questions pour l'encadrant
1.
2.

---

## Section archive : décisions techniques majeures

À chaque fois que tu prends une décision technique importante (choix d'un algorithme, changement d'approche, abandon d'une piste), note-la ici avec :
- Date
- Décision
- Pourquoi
- Alternatives considérées

### Ex : Choix de PR-AUC comme métrique principale · [DATE]

**Décision :** Utiliser PR-AUC (Precision-Recall AUC) comme métrique principale plutôt que ROC-AUC.

**Pourquoi :** Le dataset est fortement déséquilibré (3.5% de fraudes). ROC-AUC peut être très élevé (0.95+) même avec un modèle médiocre sur la classe minoritaire. PR-AUC est bien plus discriminant pour les problèmes imbalanced.

**Alternatives considérées :**
- ROC-AUC seul → rejeté (trop optimiste)
- F1-score → gardé en secondaire mais dépend du seuil
- Average Precision → équivalent à PR-AUC, utilisé en pratique

**Référence :** Saito & Rehmsmeier (2015) "The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets"

---
