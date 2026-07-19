# code2phtml

`code2phtml` est un petit outil autonome en Python permettant de convertir des fichiers de code source (Python, C, JavaScript, etc.) en fichiers HTML optimisés pour l'impression papier. 

Il résout le problème classique des longues lignes de code qui se retrouvent tronquées lors de l'impression, tout en conservant une belle coloration syntaxique grâce à `Pygments`.

## Fonctionnalités

- **Détection automatique** du langage de programmation.
- **Coloration syntaxique** avec des thèmes personnalisables (via `config/themes.json`).
- **Retour à la ligne automatique** des longues lignes pour éviter qu'elles ne soient coupées.
- **Rendu CSS optimisé pour l'impression** (masquage des bordures, marges adaptées).

## Installation

1. Clonez ce dépôt ou téléchargez les fichiers.
2. Assurez-vous d'avoir Python 3 installé sur votre machine.
3. Exécutez le script d'installation pour créer l'environnement virtuel et installer les dépendances :

```bash
chmod +x setup.sh
./setup.sh
```

## Utilisation

L'outil s'utilise en ligne de commande. Vous devez activer l'environnement virtuel (si ce n'est pas déjà fait) puis lancer le script principal avec le fichier que vous souhaitez convertir :

```bash
# Activation de l'environnement virtuel
source venv/bin/activate

# Lancement de l'outil
python dev/code2phtml.py chemin/vers/votre_fichier_de_code.ext
```

### Exemple

```bash
python dev/code2phtml.py dev/code2phtml.py
```

Un fichier HTML prêt à être imprimé sera automatiquement généré dans le dossier `export/` sous le nom `votre_fichier_de_code_2p.html`. Ouvrez-le simplement dans votre navigateur web (Chrome, Firefox, Safari...) et lancez l'impression (`Ctrl+P` ou `Cmd+P`) !

## Configuration des thèmes

Vous pouvez modifier le thème de coloration syntaxique en fonction de l'extension du fichier en éditant le fichier `config/themes.json` :

```json
{
    ".py": "tango",
    ".c": "vs",
    "default": "monokai"
}
```
Vous pouvez retrouver la liste des thèmes supportés par Pygments dans leur documentation officielle.
