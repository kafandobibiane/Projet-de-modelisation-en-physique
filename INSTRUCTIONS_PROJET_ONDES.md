# Instructions pour la génération du projet : Equation des Ondes

## Contexte

Génère un projet complet sur la simulation de l'équation des ondes en Python.
Le projet doit être conforme au sujet académique fourni (Licence 2 / Licence 3).
Le code doit être propre, niveau débutant, sans commentaires, sans emojis, sans icones.
Le design de l'interface HTML doit être professionnel, épuré, responsive, avec les couleurs bleu et blanc, sans dégradés ni bordures excessives.

---

## Structure des fichiers à créer

```
projet_ondes/
├── index.html
├── style.css
├── onde.py
├── onde_amortie.py
├── explication.txt
```

---

## Fichier 1 : `onde.py`

### Description

Programme Python qui simule la propagation de l'équation des ondes sur une corde vibrante.
Utilise la méthode des différences finies explicite (schéma de Courant).

### Contenu attendu

- Importation de numpy et matplotlib
- Paramètres : L=1, Nx=100, Nt=500
- Trois simulations séparées avec c=1, c=2, c=5
- Condition initiale : u(x,0) = sin(pi*x), vitesse initiale nulle
- Conditions aux limites : u(0,t)=0, u(L,t)=0
- Affichage de plusieurs instants sur une figure pour chaque valeur de c
- Sauvegarde des figures : onde_c1.png, onde_c2.png, onde_c5.png
- Animation pour c=1

### Règles de code

- Aucun commentaire dans le code
- Aucun emoji
- Aucune icone
- Variables nommées en anglais
- Code linéaire, pas de fonctions imbriquées complexes
- Niveau débutant : pas de classes, pas de décorateurs

### Schéma numérique à implémenter

```
u[n+1][i] = 2*u[n][i] - u[n-1][i] + r^2 * (u[n][i+1] - 2*u[n][i] + u[n][i-1])
avec r = c * dt / dx
Condition de stabilité : r <= 1, donc dt = 0.8 * dx / c
```

---

## Fichier 2 : `onde_amortie.py`

### Description

Variante du programme avec amortissement.
Equation : d2u/dt2 + alpha * du/dt = c^2 * d2u/dx2

### Contenu attendu

- Mêmes paramètres que onde.py
- Paramètre supplémentaire : alpha = 0.5
- Schéma numérique adapté pour inclure le terme d'amortissement
- Comparaison visuelle entre onde amortie et onde non amortie sur la même figure
- Sauvegarde : onde_amortie.png

### Règles de code

Mêmes règles que onde.py.

---

## Fichier 3 : `index.html`

### Description

Page HTML qui présente le projet de manière professionnelle.
Sert de rapport visuel interactif du projet.

### Sections à inclure

1. En-tête avec titre du projet et informations générales
2. Introduction et contexte
3. Présentation théorique de l'équation des ondes
4. Explication des conditions aux limites
5. Vérification analytique de la solution u = A*sin(n*pi*x/L)*cos(n*pi*c*t/L)
6. Explication de la méthode numérique (différences finies)
7. Section résultats avec emplacement pour les figures
8. Section application réelle (guitare ou corde vibrante)
9. Section onde amortie
10. Conclusion

### Design

- Couleurs : bleu (#1a73e8 ou similaire) et blanc (#ffffff)
- Police : sans-serif propre (Inter, Roboto ou system-ui)
- Pas de dégradés
- Pas de bordures excessives ou décoratives
- Responsive : fonctionne sur mobile et desktop
- Mise en page : largeur maximale 900px, centré
- Navigation fixe en haut avec liens vers les sections
- Formules mathématiques affichées lisiblement dans des blocs distincts
- Tableaux propres pour le barème et les paramètres
- Sections bien séparées avec espacement généreux

### Règles HTML/CSS

- Aucun emoji dans le HTML
- Aucune icone externe
- Aucun framework CSS externe (pas de Bootstrap)
- CSS dans le fichier style.css séparé
- JavaScript minime uniquement si nécessaire pour la navigation
- Pas de couleurs de fond trop sombres
- Contraste texte/fond respecté

---

## Fichier 4 : `style.css`

### Description

Feuille de style pour index.html.

### Règles

- Variables CSS pour les couleurs principales
- Media queries pour le responsive
- Pas de dégradés (pas de linear-gradient ou background-image)
- Bordures : uniquement fines et discrètes si nécessaire
- Couleurs principales : --blue: #1a73e8, --white: #ffffff, --light-bg: #f8f9fa, --text: #202124
- Typographie claire et lisible

---

## Fichier 5 : `explication.txt`

### Description

Fichier texte qui explique le projet en langage simple pour un etudiant debutant.
Doit permettre de comprendre tout le projet sans avoir a chercher ailleurs.

### Structure du fichier

```
EXPLICATION COMPLETE DU PROJET - EQUATION DES ONDES
=====================================================

1. QU'EST-CE QUE L'EQUATION DES ONDES ?
   - Explication en langage simple
   - Analogie avec une corde de guitare
   - Ce que signifie chaque terme de l'equation

2. LES CONDITIONS AUX LIMITES
   - Pourquoi les bouts de la corde sont fixes
   - Ce qui se passerait si un bout etait libre

3. LA SOLUTION ANALYTIQUE
   - Ce qu'est une solution analytique
   - Comment verifier qu'une fonction satisfait l'equation
   - Signification de l'amplitude A, du mode n, de la frequence

4. LA METHODE NUMERIQUE
   - Pourquoi on utilise une methode numerique
   - Ce qu'est la discretisation
   - Ce qu'est le schema de differences finies
   - La condition de stabilite et pourquoi elle est importante
   - Ce qui se passe quand le schema est instable

5. LE CODE PYTHON - EXPLICATION LIGNE PAR LIGNE
   - Explication de chaque bloc du fichier onde.py
   - Explication des variables importantes
   - Comment lire les graphiques produits

6. LES SIMULATIONS
   - Pourquoi on teste c=1, c=2 et c=5
   - Comment comparer les resultats
   - Ce que montrent les figures

7. L'ONDE AMORTIE
   - Ce qu'est l'amortissement en physique
   - Ce que represente le coefficient alpha
   - Difference entre onde amortie et non amortie

8. APPLICATION REELLE : LA GUITARE
   - Lien entre l'equation des ondes et les cordes de guitare
   - Pourquoi les notes changent selon la tension et la longueur
   - Limites du modele

9. GLOSSAIRE
   - Definitions simples des termes techniques utilises dans le projet
```

### Règles d'écriture

- Langage simple, accessible a un debutant
- Pas de jargon sans explication
- Phrases courtes et claires
- Pas d'emojis
- Pas d'abreviations non expliquees
- Ecriture sans accents pour eviter les problemes d'encodage

---

## Résumé des contraintes globales

| Critere | Règle |
|---|---|
| Commentaires dans le code | Aucun |
| Emojis | Aucun dans aucun fichier |
| Icones | Aucune |
| Niveau du code | Debutant, lineaire, lisible |
| Design | Bleu et blanc, propre, professionnel |
| Degrades CSS | Interdits |
| Bordures CSS | Minimes et discretes uniquement |
| Responsive | Obligatoire |
| Frameworks externes | Interdits |
| Langue du code | Variables en anglais |
| Langue des fichiers texte | Francais |

---

## Verification finale

Apres avoir genere tous les fichiers, verifier que :

- [ ] onde.py produit 3 figures (onde_c1.png, onde_c2.png, onde_c5.png) et une animation
- [ ] onde_amortie.py produit une figure comparative (onde_amortie.png)
- [ ] index.html s'ouvre dans un navigateur sans erreur
- [ ] Le design est bleu et blanc, sans degrades
- [ ] explication.txt couvre les 9 sections listees ci-dessus
- [ ] Aucun fichier ne contient d'emoji ou d'icone
- [ ] Le code Python ne contient aucun commentaire
