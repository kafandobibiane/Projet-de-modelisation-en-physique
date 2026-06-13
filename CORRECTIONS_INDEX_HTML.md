# Corrections a apporter au fichier index.html

## Contexte

Le fichier index.html existe deja et fonctionne.
Deux problemes sont a corriger :
1. Les formules mathematiques s'affichent en code brut au lieu d'etre rendues
2. Les sections ont un contenu trop court, il faut les remplacer par le texte complet ci-dessous

Ne pas toucher au design, au CSS, aux figures, ni a la navigation.
Ne pas ajouter d'emojis, d'icones ou de commentaires dans le code.

---

## Correction 1 : Ajouter MathJax pour le rendu des formules

Ajouter cette ligne juste avant la balise </head> :

```html
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
```

Puis remplacer toutes les formules qui s'affichent en texte brut par les blocs suivants.

Equation principale des ondes :
```html
<p>\[ \frac{\partial^2 u}{\partial t^2} = c^2 \frac{\partial^2 u}{\partial x^2} \]</p>
```

Solution analytique :
```html
<p>\[ u(x,t) = A \sin\left(\frac{n\pi x}{L}\right) \cos\left(\frac{n\pi c t}{L}\right) \]</p>
```

Schema numerique :
```html
<p>\[ u_i^{n+1} = 2u_i^n - u_i^{n-1} + r^2 \left( u_{i+1}^n - 2u_i^n + u_{i-1}^n \right) \]</p>
<p>avec \( r = \dfrac{c \Delta t}{\Delta x} \leq 1 \)</p>
```

Equation onde amortie :
```html
<p>\[ \frac{\partial^2 u}{\partial t^2} + \alpha \frac{\partial u}{\partial t} = c^2 \frac{\partial^2 u}{\partial x^2} \]</p>
```

---

## Correction 2 : Remplacer le texte de chaque section

### Section Introduction

Remplacer le contenu texte de la section Introduction par :

```html
<p>
  Les phenomenes ondulatoires sont presents dans de nombreux domaines scientifiques
  et techniques : propagation du son, vibrations mecaniques, sismologie,
  telecommunications et electromagnetisme. Ce projet etudie l'equation des ondes
  dans sa forme la plus simple, celle d'une corde vibrante fixee a ses deux extremites.
</p>
<p>
  L'objectif est de comprendre l'equation mathematique qui gouverne ce phenomene,
  de verifier une solution analytique connue, puis de simuler numeriquement la
  propagation de l'onde a l'aide de la methode des differences finies.
</p>
```

---

### Section Theorie

Apres les formules mathematiques, ajouter ce contenu :

```html
<p>
  Dans cette equation, u(x,t) represente le deplacement vertical de la corde
  au point x et a l'instant t. Le terme de gauche decrit l'acceleration de la
  corde dans le temps. Le terme de droite decrit la courbure spatiale de la corde.
  La constante c est la vitesse de propagation de l'onde : plus c est grand,
  plus l'onde se propage rapidement. Les unites associees sont : u en metres,
  x en metres, t en secondes, et c en metres par seconde.
</p>
<h3>Conditions aux limites</h3>
<p>
  La corde est fixee aux deux extremites, ce qui impose u(0,t) = 0 et u(L,t) = 0
  pour tout t. Ces conditions signifient que les bouts de la corde ne peuvent pas
  se deplacer. Elles sont necessaires pour obtenir une solution physiquement coherente.
</p>
<h3>Verification de la solution analytique</h3>
<p>
  On peut verifier que la fonction u = A sin(n pi x / L) cos(n pi c t / L) satisfait
  l'equation des ondes ainsi que les conditions aux limites. En calculant les derivees
  partielles secondes en x et en t, on obtient exactement l'egalite requise.
  Le parametre A est l'amplitude maximale du deplacement, n est le numero du mode
  propre (n=1 correspond au mode fondamental), et la frequence de vibration est
  donnee par f = n c / (2L).
</p>
```

---

### Section Methode numerique

Apres les formules du schema, ajouter ce contenu :

```html
<p>
  On discretise la corde en Nx = 100 points espaces de dx = L / (Nx-1),
  et on avance dans le temps par pas de dt = 0.8 * dx / c. A chaque instant,
  le deplacement en chaque point est calcule a partir des deux instants precedents
  et des points voisins.
</p>
<p>
  La condition de stabilite r inferieure ou egale a 1 est indispensable.
  Si cette condition n'est pas respectee, les erreurs numeriques s'amplifient
  a chaque pas de temps et la solution diverge vers l'infini. En choisissant
  dt = 0.8 * dx / c, on garantit r = 0.8, ce qui assure la stabilite du calcul.
</p>
```

---

### Section Resultats

Ajouter ce texte d'introduction avant les figures :

```html
<p>
  Trois simulations ont ete realisees en faisant varier la vitesse de propagation c.
  Pour chaque cas, on affiche le deplacement de la corde a plusieurs instants successifs.
  La condition initiale est u(x,0) = sin(pi x), qui correspond au premier mode propre
  de la corde, avec une vitesse initiale nulle.
</p>
<p>
  On observe que lorsque c augmente, la periode des oscillations diminue : l'onde
  fait des allers-retours plus rapidement. L'amplitude reste constante car il n'y
  a pas d'amortissement dans ce modele.
</p>
```

---

### Section Onde amortie

Apres la formule de l'onde amortie, ajouter ce contenu :

```html
<p>
  Le coefficient alpha represente les pertes d'energie dans le milieu : frottement
  de l'air, resistance interne du materiau. Plus alpha est grand, plus l'onde perd
  de l'energie rapidement et plus les oscillations s'attenuent. Dans la simulation,
  on utilise alpha = 0.5.
</p>
<p>
  Sur la figure ci-dessous, la courbe pleine correspond a l'onde sans amortissement
  et les courbes en pointilles correspondent a l'onde amortie. On voit clairement
  que l'amplitude diminue au fil du temps dans le cas amorti.
</p>
```

---

### Section Application reelle

Remplacer ou completer le contenu de cette section par :

```html
<h3>La guitare</h3>
<p>
  Une corde de guitare est un exemple direct d'application de l'equation des ondes.
  Lorsqu'on pince une corde, elle vibre selon plusieurs modes propres simultanement.
  La frequence fondamentale, qui determine la note jouee, est donnee par f = c / (2L),
  ou L est la longueur de la corde et c depend de la tension et de la masse lineique.
</p>
<p>
  Le luthier ajuste la tension de la corde pour modifier c et donc la frequence.
  En raccourcissant la corde avec un doigt sur le manche, on reduit L et on monte la note.
</p>
<p>
  Les limites du modele : on suppose ici une corde parfaitement flexible et homogene,
  ce qui n'est pas exactement le cas en realite. On neglige aussi la dissipation
  d'energie, le couplage avec la caisse de resonance, et les non-linearites
  pour les grandes amplitudes.
</p>
```

---

### Section Conclusion

Remplacer le contenu de la section Conclusion par :

```html
<p>
  Ce projet a permis de parcourir tout le cycle d'une etude scientifique :
  formulation theorique, verification analytique, implementation numerique
  et analyse des resultats.
</p>
<p>
  L'equation des ondes, malgre sa forme simple, permet de modeliser des phenomenes
  riches. La methode des differences finies s'est revelee efficace pour simuler
  la propagation, a condition de respecter la condition de stabilite de Courant.
  L'ajout du terme d'amortissement permet d'approcher des situations physiques
  plus realistes.
</p>
<p>
  Des extensions possibles incluent l'etude en deux dimensions spatiales,
  la prise en compte de conditions aux limites variables, ou l'application
  a des geometries plus complexes comme les membranes de tambour.
</p>
```

---

## Regles a respecter

- Ne pas modifier le design ni le CSS
- Ne pas modifier les figures ni leurs emplacements
- Ne pas modifier la navigation
- Ne pas ajouter de commentaires dans le code HTML
- Ne pas ajouter d'emojis ni d'icones
- Ne pas changer la structure des balises existantes, seulement remplacer le contenu texte
