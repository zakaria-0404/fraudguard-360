# Démarrage en 30 minutes · FraudGuard-360

Ce guide te fait démarrer le projet **concrètement**, étape par étape. À la fin, tu auras :
- Un repo GitHub opérationnel
- Un environnement Colab configuré
- Le dataset téléchargé
- Un premier notebook EDA lancé

---

## Étape 1 · Créer un compte Kaggle (5 min)

1. Aller sur https://www.kaggle.com et créer un compte (si pas déjà fait)
2. Aller dans **Settings → Account → API**
3. Cliquer sur **Create New API Token** → un fichier `kaggle.json` est téléchargé
4. **Garde ce fichier précieusement**, tu en auras besoin

5. **Important** : accepter les règles de la compétition
   - Aller sur https://www.kaggle.com/c/ieee-fraud-detection/rules
   - Cliquer sur **I Understand and Accept** (sinon le téléchargement échouera)

## Étape 2 · Créer le repo GitHub (5 min)

1. Aller sur https://github.com/new
2. Nom : `fraudguard-360`
3. Description : `Real-time bank fraud detection combining XGBoost + Autoencoder + GNN`
4. Visibilité : **Public** (pour le CV/portfolio)
5. **Ne pas** cocher "Add README" (on a déjà le nôtre)
6. Cliquer sur **Create repository**

Sur ton ordinateur (terminal) :

```bash
# Télécharger tous les fichiers de setup depuis ce projet
# Puis :
cd fraudguard-360

# Configurer ton identité Git
git config --global user.name "Ton Nom"
git config --global user.email "ton.email@example.com"

# Initialiser et pousser
bash setup_git.sh zachary-ma  # remplace par ton username GitHub
git commit -m "Initial commit: project structure + week 1 setup"
git remote add origin https://github.com/TON_USERNAME/fraudguard-360.git
git push -u origin main
```

## Étape 3 · Ouvrir Colab et configurer (10 min)

1. Aller sur https://colab.research.google.com
2. **File → Upload notebook** → uploader `notebooks/01_setup.ipynb`
3. **Runtime → Change runtime type → T4 GPU** (gratuit)
4. Exécuter les cellules **une par une** en lisant les commentaires

Quand on te demande le `kaggle.json`, upload-le.

**Premier run** : le téléchargement du dataset prend 5-10 minutes. Normal.

## Étape 4 · Vérification que tout marche (5 min)

À la fin du notebook, tu dois avoir :
- [ ] 4 fichiers Parquet dans `/content/drive/MyDrive/fraudguard-360/data/processed/`
- [ ] 4 figures PNG dans `/content/drive/MyDrive/fraudguard-360/reports/figures/`
- [ ] Le dataset accessible et des stats affichées

Si ça marche : **bravo, semaine 1 = 40% terminée !**

## Étape 5 · Rédiger la note de cadrage (3-4h)

1. Ouvrir `docs/00_note_de_cadrage.md`
2. Personnaliser les sections en italique avec tes propres mots
3. Ajouter des références bibliographiques (Google Scholar : "fraud detection deep learning")
4. Envoyer le document à Mr. Faouzi pour validation
5. **Noter ses retours dans JOURNAL.md**

## Étape 6 · Compléter le journal (30 min)

Ouvrir `JOURNAL.md` et remplir la section "Semaine 1" :
- Ce que tu as fait
- Ce qui a marché
- Ce qui a bloqué
- Les insights découverts

**Tu verras l'utilité dans 4 mois.** Crois-moi.

## Étape 7 · Planifier la réunion avec Mr. Faouzi

Envoyer un mail :

```
Objet : [PFE FraudGuard-360] Demande RDV validation cadrage

Bonjour Mr. Faouzi,

Dans le cadre de mon PFE Master Big Data & AI, j'ai terminé la phase
d'initialisation du projet FraudGuard-360 (détection de fraude bancaire
temps réel avec ML + DL + GNN).

Je souhaiterais valider avec vous :
1. La problématique et les objectifs (note de cadrage en PJ)
2. Le planning proposé (6 mois, 6 phases)
3. Les métriques de succès cibles

Seriez-vous disponible pour une réunion de 30 min cette semaine ou
la semaine prochaine ?

Cordialement,
Zachary
```

---

## Que faire si ça ne marche pas

### Colab plante / déconnecte
- **Normal** : la session Colab gratuite a 12h max et timeout après inactivité
- **Solution** : exécuter les cellules une par une, ne pas lancer "Run All" sur un long script
- **Solution avancée** : Colab Pro (~10€/mois) pour sessions plus longues

### Le téléchargement Kaggle échoue
- Vérifier que tu as accepté les règles de la compétition
- Vérifier le fichier `kaggle.json` (doit contenir `username` et `key`)
- Réessayer : `!kaggle competitions download -c ieee-fraud-detection`

### Mémoire insuffisante
- Le dataset complet (~4 Go) tient en mémoire Colab (12 Go)
- Si out of memory : sampler 50% pour l'EDA, tout garder pour l'entraînement final

### Je ne comprends pas une colonne du dataset
- Les V1-V339 sont des features Vesta anonymisées, c'est normal
- Se référer au wiki Kaggle : https://www.kaggle.com/c/ieee-fraud-detection/discussion/101203
- Lire les top kernels pour comprendre comment les autres les ont utilisées

---

## Prochaine étape : semaine 2

Une fois la semaine 1 terminée, créer `notebooks/02_eda.ipynb` et approfondir :
- Analyse bivariée (relations entre variables)
- Corrélations et multicolinéarité
- Features catégorielles en détail
- Tests statistiques
- Documentation de 10 insights forts

**Bon courage, tu tiens le bon bout !** 🚀
