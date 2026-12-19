# Résolution numérique d'équations différentielles ordinaires

Ce projet présente différentes méthodes de résolution numérique d'équations différentielles ordinaires du premier ordre. Pour rappel, il s'agit d'équations différentielles faisant intervenir une fonction d'une seule variable ainsi que sa dérivée première.

Nous comparerons les différentes méthodes sur l'exemple d'une équation test de Dahlquist.
Il s'agit d'une équation différentielle autonome, se mettant donc par définition sous la forme $\displaystyle y^{\prime}(t) = f(y(t))$ c'est-à-dire que $\displaystyle y^{\prime}(t)$ ne dépend pas de $t$

L'équation test de Dahlquist correspond au problème de Cauchy suivant :

$$
\begin{cases}
y^{\prime}(t) = -y(t) \\
y(0) = 1
\end{cases}
$$

La solution de ce problème de Cauchy est $\displaystyle y(t) = e^{- t}$

## Généralités

Dans ce projet, on cherche à approcher la solution du problème de Cauchy

$$
\begin{cases}
y^{\prime}(t) = f(y(t)) \\
y(0) = y_0
\end{cases}
$$

sur le segment $[0, T]$
Ce segment est discrétisé, c'est-à-dire que les valeurs approchées $y_i$ de la fonction $y$ sont données en certains points du segment que l'on note $\displaystyle t_i, i \in \{0, \dots, n \}$ avec $\displaystyle t_0 = 0$ et $\displaystyle t_n = T$

### Maillage

On choisit ici un maillage régulier du segment $[0, T]$, c'est-à-dire que $`\displaystyle \forall i \in \{0, \dots, n - 1 \}, t_{i + 1} - t_i = \frac{T}{n}`$
Autrement dit, les $t_i$ sont également espacés avec un pas $\displaystyle h = \frac{T}{n}$

### Passage de $y_i$ à $y_{i + 1}$

Chaque méthode présentée ici donne une manière différente de calculer $y_{i + 1}$ en fonction de $y_i$
Cela revient à estimer la valeur moyenne de $y^{\prime}$ sur le segment $[t_i, t_{i + 1}]$ puis à la multiplier par le pas $h$ pour déterminer l'incrément $y_{i + 1} - y_i$
Les méthodes présentées ici sont dites explicites, c'est-à-dire que $y_{i + 1}$ est défini explicitement et non pas comme la solution d'une équation.

## Méthode d'Euler explicite

Du nom de Leonhard Euler (1707 - 1783), mathématicien suisse.

La méthode d'Euler explicite est la méthode la plus simple et la première à être enseignée.

## Méthodes de Runge-Kutta

Du nom de Carl Runge (1856 - 1927) et Wilhelm Martin Kutta 1867 - 1944), mathématiciens allemands.

### Méthode de Runge-Kutta d'ordre 2

À venir.

### Méthode de Runge-Kutta d'ordre 4

À venir.

