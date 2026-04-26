#!/bin/bash
# ============ FraudGuard-360 · Script d'initialisation ============
# Usage : bash setup_git.sh <TON_USERNAME_GITHUB>
#
# Ce script initialise Git, fait le premier commit, et prépare pour push GitHub.

set -e  # stopper au premier erreur

if [ -z "$1" ]; then
    echo "Usage : bash setup_git.sh <TON_USERNAME_GITHUB>"
    echo "Ex    : bash setup_git.sh zachary-ma"
    exit 1
fi

GITHUB_USER=$1
REPO_NAME="fraudguard-360"

echo "=== Initialisation du repo Git pour $REPO_NAME ==="

# Initialiser git si pas déjà fait
if [ ! -d ".git" ]; then
    git init
    git branch -M main
    echo "✓ Repo Git initialisé"
fi

# Créer les fichiers .gitkeep pour préserver la structure
touch data/raw/.gitkeep
touch data/processed/.gitkeep
touch data/external/.gitkeep
touch models/.gitkeep
touch reports/figures/.gitkeep

# Configuration utilisateur (à adapter)
echo ""
echo "Configure ton identité Git (si pas déjà fait) :"
echo "  git config --global user.name 'Ton Nom'"
echo "  git config --global user.email 'ton.email@example.com'"
echo ""

# Ajouter tous les fichiers
git add .
git status

echo ""
echo "Prêt à commiter. Exécute maintenant :"
echo ""
echo "  git commit -m 'Initial commit: project structure + week 1 setup'"
echo ""
echo "Puis crée le repo sur GitHub.com et :"
echo ""
echo "  git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git"
echo "  git push -u origin main"
echo ""
echo "✓ Setup terminé !"
