# Projet : Équation des ondes

Description
- Projet pédagogique (L2/L3) simulant l'équation des ondes 1D sur une corde fixée par différences finies.

Contenu du dossier
- [projet_ondes/index.html](projet_ondes/index.html)
- [projet_ondes/style.css](projet_ondes/style.css)
- [projet_ondes/onde.py](projet_ondes/onde.py)
- [projet_ondes/onde_amortie.py](projet_ondes/onde_amortie.py)
- [projet_ondes/make_gif.py](projet_ondes/make_gif.py)
- [projet_ondes/explication.txt](projet_ondes/explication.txt)

Prérequis
- Python 3.8+
- pip

Installation des dépendances
```powershell
python -m pip install --user numpy matplotlib pillow
```

Exécution
- Générer les figures et l'animation :
```powershell
python projet_ondes/onde.py
python projet_ondes/onde_amortie.py
python projet_ondes/make_gif.py
```

Fichiers produits
- `onde_c1.png`, `onde_c2.png`, `onde_c5.png` : figures des profils aux instants choisis
- `onde_amortie.png` : comparaison onde non amortie / amortie
- `onde_c1.gif` : animation (c=1)

Nouvel outil
- `projet_ondes/simuler_corde.py` : script centralisé pour simuler la corde, afficher plusieurs instants et sauvegarder une animation GIF.

Exemples d'utilisation
```powershell
python projet_ondes/simuler_corde.py                # snapshot + onde.gif
python projet_ondes/simuler_corde.py --ic gauss      # condition initiale gaussienne
python projet_ondes/simuler_corde.py --damped --alpha 0.3 --out-prefix=onde_amorti
python projet_ondes/simuler_corde.py --no-gif       # n'enregistre pas le GIF
```

Remarques
- Le code Python respecte les consignes : pas de commentaires, pas d'emojis, variables en anglais, niveau débutant.
- Le site `index.html` est responsive et utilise les couleurs bleu/blanc définies dans `style.css`.

Support
- Si vous souhaitez des raffinements (texte, styles, plus d'animations), dites-moi quoi modifier.
