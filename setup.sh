#!/bin/bash
# Créer l'environnement virtuel pour code2phtml
python3 -m venv venv

# Activer l'environnement virtuel
source venv/bin/activate

# Mettre à jour pip
pip install --upgrade pip

# Installer les dépendances
pip install -r requirements.txt

echo -e "\033[92mEnvironment ready for code2phtml!\033[0m"
