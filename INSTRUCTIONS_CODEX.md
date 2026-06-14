# INSTRUCTIONS CODEX - PROJET EQUATION DES ONDES

## Contexte

Projet universitaire de modélisation mathématique portant sur l'équation des ondes.
Niveau Licence 2 / Licence 3. Le projet comprend une application web interactive, un code Python de simulation, et un fichier d'explication complet.

---

## Contraintes globales

- Aucun emoji, aucune icone decorative dans le code
- Aucun commentaire dans le code source
- Code propre, lisible, structure
- Design professionnel : typographie soignee, espacement genereux, palette sobre
- Pas de degrades, pas de bordures exagerees
- Responsive (desktop prioritaire)
- Langue : Francais

---

## Structure des fichiers a creer

```
projet-ondes/
├── index.html
├── style.css
├── main.js
├── simulation.py
├── animation.py
├── experiences.py
├── explication.txt
```

---

## Etape 1 — Fichier `index.html`

### Objectif

Page web interactive presentant le projet complet avec navigation par sections.

### Sections a inclure dans l'ordre

1. En-tete avec titre du projet et navigation
2. Partie I : Etude theorique
3. Partie II : Conditions aux limites
4. Partie III : Verification analytique
5. Partie IV : Methode numerique
6. Partie V : Implementation + simulation interactive canvas + animation GIF
7. Partie VI : Experiences numeriques (3 canvas simultanement + tableau + figures)
8. Partie VII : Application reelle (guitare)
9. Bonus : Onde amortie
10. Pied de page

### Contenu exact de chaque section

**Section Partie I — Etude theorique**

Afficher l'equation des ondes :
```
d²u/dt² = c² * d²u/dx²
```
Expliquer en texte :
- u(x,t) : deplacement vertical de la corde au point x a l'instant t
- x : position le long de la corde (en metres)
- t : temps (en secondes)
- c : vitesse de propagation de l'onde (en m/s)
- Le membre gauche represente l'acceleration du point de la corde
- Le membre droit represente la courbure spatiale multipliee par c²
- Trois exemples d'application : vibration d'une corde de guitare, propagation d'une onde sismique, transmission d'un signal acoustique

**Section Partie II — Conditions aux limites**

Afficher :
```
u(0, t) = 0
u(L, t) = 0
```
Expliquer :
- La corde est fixee aux deux extremites, elles ne peuvent pas se deplacer
- Ces conditions sont necessaires pour que la solution soit unique et physiquement coherente
- Si une extremite devient libre : la condition devient du/dx = 0 a cette extremite, ce qui permet une reflexion de l'onde sans inversion

**Section Partie III — Verification analytique**

Afficher la solution :
```
u(x, t) = A * sin(nπx/L) * cos(nπct/L)
```
Afficher les derivees calculees :
```
ux  = A * (nπ/L) * cos(nπx/L) * cos(nπct/L)
uxx = -A * (nπ/L)² * sin(nπx/L) * cos(nπct/L)
ut  = -A * (nπc/L) * sin(nπx/L) * sin(nπct/L)
utt = -A * (nπc/L)² * sin(nπx/L) * cos(nπct/L)
```
Afficher la verification :
```
utt = c² * uxx
-A(nπc/L)² sin(nπx/L)cos(nπct/L) = c² * [-A(nπ/L)² sin(nπx/L)cos(nπct/L)]
=> Identite verifiee
```
Expliquer :
- A : amplitude maximale du deplacement
- n : numero du mode propre (n=1 mode fondamental, n=2,3... harmoniques)
- Frequence de vibration : f = nπc / (2πL) = nc / (2L)

**Section Partie IV — Methode numerique**

Afficher le schema :
```
u[i][n+1] = 2*u[i][n] - u[i][n-1] + r² * (u[i+1][n] - 2*u[i][n] + u[i-1][n])
r = c * dt / dx
```
Expliquer :
- Methode : differences finies explicites centrees (schema de Stormer-Verlet)
- Discretisation : le domaine [0,L] est divise en Nx points, le temps en Nt pas
- Condition de stabilite CFL : r = c*dt/dx doit etre <= 1
- Si r > 1 : le schema devient instable, les erreurs s'amplifient exponentiellement et la solution diverge

**Section Partie V — Implementation**

Afficher les parametres utilises :
```
L  = 1       (longueur de la corde)
c  = 1       (vitesse de propagation)
Nx = 100     (nombre de points en espace)
Nt = 500     (nombre de pas en temps)
u(x,0) = sin(πx)   (condition initiale)
du/dt(x,0) = 0     (vitesse initiale nulle)
```

Afficher sous les parametres le code complet du fichier simulation.py dans un bloc pre/code avec bouton Copier.

Ajouter ensuite une sous-section intitulee "Simulation Python — Corde vibrante (c = 1 m/s)" qui contient :

1. Un canvas HTML5 (id="canvas-simulation", width=800, height=300) avec fond blanc et axes sobres.
2. Des boutons de controle sous le canvas :
   - Bouton "Lancer" : demarre l'animation frame par frame
   - Bouton "Pause" : met en pause
   - Bouton "Reinitialiser" : remet t=0
   - Un champ input de type range (slider) pour choisir c entre 0.5 et 5 avec pas 0.5, affichant la valeur selectionnee
3. Un affichage textuel sous les boutons montrant : "t = 0.000 s" qui se met a jour en temps reel
4. La simulation dans le canvas doit :
   - Calculer u(x,t) = sin(pi*x) * cos(pi*c*t) pour x de 0 a 1 (solution analytique mode n=1)
   - Tracer la corde en couleur #2563EB avec lineWidth=2
   - Afficher une ligne horizontale en pointilles gris clair representant la position d'equilibre
   - Marquer les deux extremites fixees par des points noirs
   - Mettre a jour t a chaque frame avec dt = 0.02
   - Boucler quand t > 4 secondes
5. Le code JavaScript de cette simulation doit etre dans main.js, pas dans une balise script inline

Afficher ensuite une sous-section intitulee "Animation de la propagation" qui contient :
- Une balise img pointant vers "animation_onde.gif" avec alt="Animation de la propagation de l'onde"
- Un texte sous l'image : "Le fichier animation_onde.gif est genere par le script animation.py"
- Style de l'image : largeur 100%, border-radius 6px, ombre legere

**Section Partie VI — Experiences**

Ajouter en haut de cette section une sous-section intitulee "Simulation interactive — Comparaison des trois cas" qui contient :

1. Trois canvas cote a cote (disposition en grille 3 colonnes sur desktop, 1 colonne sur mobile) :
   - Canvas cas1 (c=1) : trace en couleur #0D1B2A
   - Canvas cas2 (c=2) : trace en couleur #2563EB
   - Canvas cas3 (c=5) : trace en couleur #93C5FD
   - Chaque canvas : width=260, height=160, avec titre au-dessus indiquant "c = X m/s"
2. Un bouton unique "Lancer les 3 simulations" qui demarre les trois animations simultanement
3. Un bouton "Pause" qui arrete les trois
4. Sous les canvas, afficher pour chaque cas : "Periode T = X s" calcule dynamiquement

Puis afficher le tableau comparatif des trois cas :

| Parametre       | Cas 1 (c=1) | Cas 2 (c=2) | Cas 3 (c=5) |
|-----------------|-------------|-------------|-------------|
| Vitesse (m/s)   | 1           | 2           | 5           |
| Periode (s)     | 2           | 1           | 0.4         |
| Energie         | Faible      | Moderee     | Elevee      |
| Comportement    | Lent        | Rapide      | Tres rapide |

Puis afficher une analyse textuelle de chaque cas :

Cas 1 (c = 1 m/s) : La corde oscille lentement avec une periode de 2 secondes. C'est le cas de reference. L'energie transportee est minimale parmi les trois cas.

Cas 2 (c = 2 m/s) : La vitesse de propagation est doublee, ce qui reduit la periode de moitie (T = 1 s). L'onde effectue deux allers-retours la ou le cas 1 n'en fait qu'un.

Cas 3 (c = 5 m/s) : La propagation est tres rapide, la periode tombe a 0.4 secondes. L'energie transportee est proportionnelle a c², soit 25 fois superieure au cas 1.

Puis afficher le code complet du fichier experiences.py dans un bloc pre/code avec bouton Copier.

Afficher ensuite une balise img pointant vers "experiences_comparaison.png" avec alt="Comparaison des trois cas" et style largeur 100%, border-radius 6px.

**Section Partie VII — Application reelle (guitare)**

Expliquer :
- Une corde de guitare vibre selon l'equation des ondes
- La frequence fondamentale est f = c / (2L)
- c depend de la tension T et de la densite lineique mu : c = sqrt(T/mu)
- Les harmoniques n=2,3... donnent les partiels du son musical
- Limites du modele : la corde reelle a de l'amortissement, une section non nulle, et des couplages avec la table d'harmonie

**Section Bonus — Onde amortie**

Afficher l'equation :
```
d²u/dt² + α * du/dt = c² * d²u/dx²
```
Expliquer :
- α > 0 represente les pertes d'energie par frottement visqueux
- Le schema numerique modifie devient :
  u[i][n+1] = (2*u[i][n] - u[i][n-1]*(1 - α*dt/2) + r²*(u[i+1][n] - 2*u[i][n] + u[i-1][n])) / (1 + α*dt/2)
- L'amplitude diminue exponentiellement avec le temps

### Exigences HTML

- Utiliser des balises semantiques : header, nav, main, section, footer
- Chaque section a un id correspondant a son nom (ex: id="partie-1")
- La navigation en haut contient des liens ancres vers chaque section
- Les formules mathematiques sont affichees dans des blocs pre/code
- Un bouton de retour en haut flottant en bas a droite

---

## Etape 2 — Fichier `style.css`

### Palette de couleurs

```
--couleur-fond       : #F8F9FA
--couleur-fond-carte : #FFFFFF
--couleur-texte      : #1A1A2E
--couleur-titre      : #0D1B2A
--couleur-accent     : #2563EB
--couleur-accent-2   : #1E3A5F
--couleur-code       : #F1F5F9
--couleur-bordure    : #E2E8F0
--couleur-sous-texte : #64748B
```

### Typographie

```
Police titres    : 'Playfair Display', serif (importer depuis Google Fonts)
Police corps     : 'Inter', sans-serif (importer depuis Google Fonts)
Police code      : 'JetBrains Mono', monospace (importer depuis Google Fonts)

Tailles :
- h1 : 2.5rem, poids 700
- h2 : 1.75rem, poids 600
- h3 : 1.25rem, poids 600
- Corps : 1rem, hauteur de ligne 1.75
- Code : 0.9rem
```

### Layout

```
Largeur max du contenu : 900px, centre avec margin auto
Padding lateral : 2rem
Espacement entre sections : 5rem
```

### Navigation

```
Position : sticky, top 0
Fond : blanc avec ombre legere (box-shadow: 0 1px 3px rgba(0,0,0,0.08))
Liens disposes en ligne, espacement uniforme
Lien actif : couleur accent, souligement sobre
```

### Cartes de section

```
Fond blanc
Border-radius : 8px
Ombre : 0 2px 8px rgba(0,0,0,0.06)
Padding interne : 2.5rem
Pas de bordure coloree exageree
Un filet discret de 1px en haut (#E2E8F0) pour separer visuellement
```

### Blocs de code

```
Fond : --couleur-code
Police : JetBrains Mono
Border-radius : 6px
Padding : 1.25rem 1.5rem
Overflow-x : auto
Pas de bordure coloree, uniquement fond gris clair
```

### Tableau

```
Largeur 100%
En-tetes : fond --couleur-titre, texte blanc, poids 500
Lignes alternees : blanc / #F8FAFC
Cellules : padding 0.75rem 1rem
Bordures : 1px solid --couleur-bordure
```

### Bouton retour en haut

```
Position fixe, bas 2rem, droite 2rem
Fond --couleur-accent
Couleur texte blanc
Dimensions : 44px x 44px
Border-radius : 6px
Aucune ombre exageree
```

---

## Etape 3 — Fichier `main.js`

### Fonctionnalites

1. Navigation active : surligner le lien de navigation correspondant a la section visible lors du scroll (IntersectionObserver)
2. Bouton retour en haut : afficher uniquement apres 300px de scroll, clic ramene en haut en smooth scroll
3. Copie de code : ajouter un bouton "Copier" en haut a droite de chaque bloc pre/code, texte change en "Copie" pendant 2 secondes
4. Aucune bibliotheque externe, JavaScript natif uniquement

### Simulation canvas Partie V (simulation principale)

Implementer dans main.js les fonctions suivantes :

```
Variables globales :
  animationId_sim = null
  t_sim = 0
  c_sim = 1
  dt_sim = 0.02
  estEnPause_sim = false

Fonction drawSimulation(canvas, t, c, couleur) :
  ctx = canvas.getContext('2d')
  Effacer le canvas
  Dessiner une ligne horizontale pointillee grise au milieu (y = hauteur/2)
  Boucle x de 0 a 1 par pas de 1/(canvas.width-1) :
    u = Math.sin(Math.PI * x) * Math.cos(Math.PI * c * t)
    xPixel = x * canvas.width
    yPixel = hauteur/2 - u * (hauteur/2 - 20)
  Tracer le chemin en couleur, lineWidth=2
  Dessiner deux points noirs aux extremites gauche et droite

Fonction lancerSimulation() :
  Si animationId_sim != null : annuler l'animation precedente
  Boucle requestAnimationFrame :
    t_sim += dt_sim
    Si t_sim > 4 : t_sim = 0
    Appeler drawSimulation avec le canvas principal
    Mettre a jour l'affichage du temps
    Continuer si pas en pause

Bouton Lancer : appelle lancerSimulation()
Bouton Pause : bascule estEnPause_sim
Bouton Reinitialiser : t_sim=0, drawSimulation une fois, afficher t=0.000s
Slider c : met a jour c_sim et l'affichage de la valeur
```

### Simulation canvas Partie VI (trois cas simultanement)

```
Variables globales :
  animationId_exp = null
  t_exp = 0
  estEnPause_exp = false
  casExperiences = [
    { c: 1, couleur: '#0D1B2A', canvasId: 'canvas-cas1' },
    { c: 2, couleur: '#2563EB', canvasId: 'canvas-cas2' },
    { c: 5, couleur: '#93C5FD', canvasId: 'canvas-cas3' }
  ]

Bouton "Lancer les 3 simulations" :
  Lance une boucle requestAnimationFrame unique
  A chaque frame : incrementer t_exp de 0.02, boucler a 4s
  Pour chaque cas dans casExperiences : appeler drawSimulation avec le canvas et les parametres du cas

Bouton "Pause" : bascule estEnPause_exp
```

---

## Etape 4 — Fichier `simulation.py`

### Objectif

Simuler la propagation de l'onde sur une corde et afficher plusieurs instants.

### Code exact a produire

```python
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams['font.family'] = 'serif'
mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['axes.spines.right'] = False

L = 1.0
c = 1.0
Nx = 100
Nt = 500
dx = L / (Nx - 1)
dt = 0.8 * dx / c
r = c * dt / dx

x = np.linspace(0, L, Nx)
u = np.zeros((Nt, Nx))
u[0] = np.sin(np.pi * x)
u[1] = u[0]

for n in range(1, Nt - 1):
    for i in range(1, Nx - 1):
        u[n+1, i] = (2 * u[n, i] - u[n-1, i]
                     + r**2 * (u[n, i+1] - 2*u[n, i] + u[n, i-1]))
    u[n+1, 0] = 0
    u[n+1, Nx-1] = 0

instants = [0, 50, 100, 200, 350, 499]
couleurs = ['#0D1B2A', '#1E3A5F', '#2563EB', '#3B82F6', '#93C5FD', '#BFDBFE']

fig, ax = plt.subplots(figsize=(10, 5))
for idx, n in enumerate(instants):
    t_val = n * dt
    ax.plot(x, u[n], color=couleurs[idx], linewidth=1.5, label=f't = {t_val:.3f} s')

ax.set_xlabel('Position x (m)', fontsize=11)
ax.set_ylabel('Deplacement u(x,t)', fontsize=11)
ax.set_title('Propagation de l\'onde sur une corde vibrante (c = 1 m/s)', fontsize=13, fontweight='bold')
ax.legend(fontsize=9, frameon=False)
ax.set_ylim(-1.2, 1.2)
plt.tight_layout()
plt.savefig('simulation_c1.png', dpi=150, bbox_inches='tight')
plt.show()
```

---

## Etape 5 — Fichier `animation.py`

### Objectif

Produire une animation de la propagation de l'onde.

### Code exact a produire

```python
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib as mpl

mpl.rcParams['font.family'] = 'serif'
mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['axes.spines.right'] = False

L = 1.0
c = 1.0
Nx = 100
Nt = 500
dx = L / (Nx - 1)
dt = 0.8 * dx / c
r = c * dt / dx

x = np.linspace(0, L, Nx)
u = np.zeros((Nt, Nx))
u[0] = np.sin(np.pi * x)
u[1] = u[0]

for n in range(1, Nt - 1):
    for i in range(1, Nx - 1):
        u[n+1, i] = (2 * u[n, i] - u[n-1, i]
                     + r**2 * (u[n, i+1] - 2*u[n, i] + u[n, i-1]))
    u[n+1, 0] = 0
    u[n+1, Nx-1] = 0

fig, ax = plt.subplots(figsize=(10, 4))
line, = ax.plot(x, u[0], color='#2563EB', linewidth=2)
time_text = ax.text(0.02, 0.92, '', transform=ax.transAxes, fontsize=10)

ax.set_xlim(0, L)
ax.set_ylim(-1.2, 1.2)
ax.set_xlabel('Position x (m)', fontsize=11)
ax.set_ylabel('Deplacement u(x,t)', fontsize=11)
ax.set_title('Animation de la propagation de l\'onde (c = 1 m/s)', fontsize=13, fontweight='bold')

def update(frame):
    line.set_ydata(u[frame])
    time_text.set_text(f't = {frame * dt:.3f} s')
    return line, time_text

ani = animation.FuncAnimation(fig, update, frames=range(0, Nt, 2), interval=20, blit=True)
ani.save('animation_onde.gif', writer='pillow', fps=30)
plt.show()
```

---

## Etape 6 — Fichier `experiences.py`

### Objectif

Simuler les trois cas c=1, c=2, c=5 et produire une figure comparative.

### Code exact a produire

```python
import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

mpl.rcParams['font.family'] = 'serif'
mpl.rcParams['axes.spines.top'] = False
mpl.rcParams['axes.spines.right'] = False

L = 1.0
Nx = 100
Nt = 500
valeurs_c = [1.0, 2.0, 5.0]
couleurs = ['#0D1B2A', '#2563EB', '#93C5FD']

def simuler(c):
    dx = L / (Nx - 1)
    dt = 0.8 * dx / c
    r = c * dt / dx
    x = np.linspace(0, L, Nx)
    u = np.zeros((Nt, Nx))
    u[0] = np.sin(np.pi * x)
    u[1] = u[0]
    for n in range(1, Nt - 1):
        for i in range(1, Nx - 1):
            u[n+1, i] = (2 * u[n, i] - u[n-1, i]
                         + r**2 * (u[n, i+1] - 2*u[n, i] + u[n, i-1]))
        u[n+1, 0] = 0
        u[n+1, Nx-1] = 0
    return x, u, dt

fig, axes = plt.subplots(3, 1, figsize=(10, 11), sharex=True)

for idx, c in enumerate(valeurs_c):
    x, u, dt = simuler(c)
    instants = [0, int(Nt * 0.1), int(Nt * 0.3), int(Nt * 0.6)]
    ax = axes[idx]
    for j, n in enumerate(instants):
        alpha = 0.4 + 0.2 * j
        ax.plot(x, u[n], color=couleurs[idx], linewidth=1.5, alpha=alpha, label=f't = {n*dt:.3f} s')
    ax.set_ylim(-1.2, 1.2)
    ax.set_ylabel('u(x,t)', fontsize=10)
    ax.set_title(f'Cas c = {c} m/s — Periode T = {2*L/c:.2f} s', fontsize=11, fontweight='bold')
    ax.legend(fontsize=8, frameon=False, ncol=4)

axes[-1].set_xlabel('Position x (m)', fontsize=11)
fig.suptitle('Comparaison des experiences numeriques', fontsize=14, fontweight='bold', y=1.01)
plt.tight_layout()
plt.savefig('experiences_comparaison.png', dpi=150, bbox_inches='tight')
plt.show()
```

---

## Etape 7 — Fichier `explication.txt`

### Objectif

Fichier texte complet expliquant le projet de facon pedagogique, sans jargon excessif.

### Structure et contenu exact a rediger

```
EXPLICATION COMPLETE DU PROJET - EQUATION DES ONDES
====================================================

1. QU'EST-CE QU'UNE ONDE ?

Une onde est une perturbation qui se propage dans un milieu sans que la matiere elle-meme
se deplace en bloc. Par exemple, quand tu pinces une corde de guitare, la corde vibre sur
place mais le son se propage dans l'air jusqu'a tes oreilles.

Dans ce projet, on etudie une corde vibrante de longueur L, fixee a ses deux extremites,
et on cherche a calculer la position de chaque point de la corde a chaque instant.


2. L'EQUATION DES ONDES

L'equation que l'on etudie est :

    d²u/dt² = c² * d²u/dx²

- u(x,t) est le deplacement vertical du point de la corde situe a la position x au temps t
- d²u/dt² est l'acceleration de ce point (comment sa vitesse change dans le temps)
- d²u/dx² est la courbure de la corde a cet endroit (comme elle est "courbee" en espace)
- c est la vitesse a laquelle l'onde se deplace (en metres par seconde)

En clair : l'acceleration d'un point de la corde est proportionnelle a la courbure de ses voisins.
Plus la corde est courbee autour d'un point, plus ce point accelere.


3. LES CONDITIONS AUX LIMITES

La corde est fixee aux deux bouts, donc :

    u(0, t) = 0    le point x=0 ne bouge jamais
    u(L, t) = 0    le point x=L ne bouge jamais

Ces conditions sont indispensables pour que l'equation ait une solution unique.
Sans elles, la corde pourrait osciller n'importe comment.

Si une extremite etait libre, la condition deviendrait :
    du/dx = 0 a cette extremite
Ce qui signifie que l'onde se reflechit sans changer de signe.


4. LA SOLUTION ANALYTIQUE

On peut montrer mathematiquement que la fonction suivante est une solution exacte :

    u(x, t) = A * sin(nπx/L) * cos(nπct/L)

Voici ce que signifient les parametres :

- A (amplitude) : le deplacement maximal de la corde
- n (mode propre) : entier qui indique la forme de la vibration
    * n=1 : la corde a une seule bosse (mode fondamental)
    * n=2 : la corde a deux bosses (premiere harmonique)
    * n=3 : trois bosses, etc.
- Frequence de vibration : f = nc / (2L)
    * Plus n est grand, plus la frequence est elevee
    * Plus c est grand, plus la frequence est elevee
    * Plus L est grand, plus la frequence est basse

Pour verifier que c'est une solution, on calcule les derivees :

    ux  = A * (nπ/L) * cos(nπx/L) * cos(nπct/L)
    uxx = -A * (nπ/L)² * sin(nπx/L) * cos(nπct/L)

    ut  = -A * (nπc/L) * sin(nπx/L) * sin(nπct/L)
    utt = -A * (nπc/L)² * sin(nπx/L) * cos(nπct/L)

En substituant dans l'equation :
    utt = c² * uxx
    -A(nπc/L)² sin(...) cos(...) = c² * (-A(nπ/L)² sin(...) cos(...))
    => Les deux membres sont egaux. La solution est bien verifiee.


5. LA METHODE NUMERIQUE

Il n'est pas toujours possible de trouver une solution exacte. On utilise donc une methode
numerique : on divise le temps et l'espace en petits intervalles, et on calcule la solution
point par point.

La formule utilisee (differences finies explicites) est :

    u[i][n+1] = 2*u[i][n] - u[i][n-1] + r² * (u[i+1][n] - 2*u[i][n] + u[i-1][n])

Avec r = c * dt / dx.

Traduction en francais :
    "La position future du point i = 2 fois sa position actuelle
     moins sa position precedente
     plus une correction tenant compte de ses voisins gauche et droite"

Condition de stabilite (CFL) : r doit etre inferieur ou egal a 1.
Si r > 1, le calcul devient instable : les valeurs grandissent sans controle et la simulation
produit des resultats sans sens physique.

Dans le code, on choisit dt = 0.8 * dx / c pour garantir r = 0.8 < 1.


6. LES EXPERIENCES NUMERIQUES

On realise trois simulations avec des vitesses differentes :

Cas 1 (c = 1 m/s) :
    Periode T = 2L/c = 2 secondes. L'onde oscille lentement.
    L'energie transportee est faible.

Cas 2 (c = 2 m/s) :
    Periode T = 1 seconde. L'onde oscille deux fois plus vite.
    Meme forme spatiale, mais evolution temporelle plus rapide.

Cas 3 (c = 5 m/s) :
    Periode T = 0.4 seconde. L'onde oscille tres rapidement.
    L'energie transportee est beaucoup plus elevee.

Conclusion : augmenter c accelere la propagation, reduit la periode, et augmente l'energie.


7. APPLICATION REELLE : LA GUITARE

La corde de guitare est un exemple direct de l'equation des ondes.

- La frequence du son emis est : f = c / (2L)
- La vitesse de propagation c depend de la tension de la corde T et de sa densite mu :
    c = racine(T / mu)
- Augmenter la tension (accorder la guitare) augmente c, donc augmente la frequence (son plus aigu)
- Appuyer sur une frette raccourcit L, ce qui augmente aussi la frequence

Limites du modele utilise :
- La corde reelle a de l'amortissement (le son decroit avec le temps)
- La corde a une epaisseur non nulle
- Elle est couplee avec la table d'harmonie de la guitare
- Les grands deplacements ne sont pas lineaires


8. L'ONDE AMORTIE (BONUS)

L'equation modifiee avec amortissement est :

    d²u/dt² + α * du/dt = c² * d²u/dx²

Le terme α * du/dt represente une force de frottement proportionnelle a la vitesse.
Plus α est grand, plus l'onde s'eteint rapidement.

Le schema numerique est adapte :

    u[i][n+1] = (2*u[i][n] - u[i][n-1]*(1 - α*dt/2) + r²*(u[i+1][n] - 2*u[i][n] + u[i-1][n]))
                / (1 + α*dt/2)

Avec α = 0 on retrouve exactement le cas non amorti.


9. RESUME DU CODE

simulation.py  : calcule et affiche la propagation a plusieurs instants (c=1)
animation.py   : produit une animation GIF de la vibration de la corde
experiences.py : compare les trois cas c=1, c=2, c=5 sur une figure a trois panneaux

Les figures produites sont :
    simulation_c1.png         : instantanes de la corde a differents temps
    animation_onde.gif        : animation de la propagation
    experiences_comparaison.png : comparaison des trois vitesses


10. COMMENT LIRE LES GRAPHIQUES

- L'axe horizontal represente la position x le long de la corde (de 0 a L=1 m)
- L'axe vertical represente le deplacement u de la corde (en metres)
- Chaque courbe correspond a un instant different
- Les extremites restent toujours a zero (conditions aux limites)
- L'onde "rebondit" entre les deux extremites fixes

====================================================
FIN DE L'EXPLICATION
====================================================
```

---

## Ordre d'execution pour Codex

1. Creer `style.css` en premier
2. Creer `index.html` et y integrer les references a `style.css` et `main.js`
3. Creer `main.js`
4. Creer `simulation.py`
5. Creer `animation.py`
6. Creer `experiences.py`
7. Creer `explication.txt` avec le contenu exact fourni ci-dessus
8. Verifier que tous les fichiers sont dans le meme dossier `projet-ondes/`

---

## Verification finale

Avant de livrer, verifier :

- [ ] Aucun emoji dans aucun fichier
- [ ] Aucun commentaire dans le code Python et JavaScript
- [ ] La page HTML est lisible sans erreur dans un navigateur
- [ ] Les trois fichiers Python s'executent sans erreur avec numpy et matplotlib installes
- [ ] Le fichier explication.txt est complet et lisible
- [ ] La navigation de la page web fonctionne correctement
- [ ] Le design est sobre, professionnel, sans degrades ni bordures exagerees
- [ ] La simulation canvas en Partie V fonctionne : la corde se deplace visuellement
- [ ] Le slider de vitesse c met a jour la simulation en temps reel
- [ ] Les 3 canvas en Partie VI s'animent simultanement au clic du bouton
- [ ] Les images simulation_c1.png et experiences_comparaison.png s'affichent dans la page
- [ ] L'image animation_onde.gif s'affiche dans la page
