# Résolution numérique d'équations différentielles ordinaires autonomes du premier ordre

Ce projet présente différentes méthodes de résolution numérique d'équations différentielles ordinaires autonomes du premier ordre.\
Quelques définitions en guise de rappel :
- Une équation différentielle ordinaire est une équation fonctionnelle (dont l'inconnue est une fonction) faisant intervenir une fonction et ses dérivées selon une seule variable.
- L'ordre d'une équation différentielle ordinaire est déterminé par le plus haut degré de dérivation.

Une équation différentielle ordinaire du premier ordre se met ainsi sous la forme $`y'(t) = f(t, y(t))`$\
De plus, une équation autonome ne fait pas intervenir la variable indépendante, $`t`$ en l'occurence. Par définition, une équation différentielle ordinaire autonome du premier ordre s'écrit donc $`y'(t) = f(y(t))`$\
Nous comparerons les différentes méthodes sur l'exemple d'une équation test de Dahlquist.

## Généralités sur les méthodes de résolution

Dans ce projet, on cherche à approcher la solution du problème de Cauchy (équation différentielle à laquelle on associe une condition dite "initiale") suivant :

$$
\begin{cases}
y^{\prime}(t) = f(y(t)) \\
y(0) = y^0
\end{cases}
$$

sur le segment $[0, T]$\
Ce segment est discrétisé, c'est-à-dire que les valeurs approchées $y_i$ de la fonction $y$ sont données en certains points du segment que l'on note $\displaystyle t_i, i \in \{0, \dots, n \}$ avec $\displaystyle t_0 = 0$ et $\displaystyle t_n = T$

### Maillage

On choisit ici un maillage régulier du segment $[0, T]$, c'est-à-dire que $`\displaystyle \forall i \in \{0, \dots, n - 1 \}, t_{i + 1} - t_i = \frac{T}{n}`$\
Autrement dit, les $t_i$ sont également espacés avec un pas $\displaystyle h = \frac{T}{n}$

### Passage de $y_i$ à $y_{i + 1}$

Chaque méthode présentée ici donne une manière différente de calculer $y_{i + 1}$ en fonction de $y_i$ mais en s'appuyant sur le même principe.\
On part de la relation $`\displaystyle y(t_{i + 1}) = y(t_i) + \int_{t_i}^{t_{i + 1}} f(t) dt`$\
Si l'on note $`\hat{f_i}`$ une approximation de la valeur moyenne de $`f`$ sur le segment $`[t_i, t_{i + 1}]`$, le passage de $`y_i`$ à $`y_{i + 1}`$ s'effectue par la relation $`\forall i \in \{0, \dots, n - 1 \}, y_{i + 1} = y_i + h \hat{f_i}`$\
La différence entre les 3 méthodes présentées ci-dessous se trouve précisément dans le mode de calcul de $`\hat{f_i}`$

## Méthode d'Euler explicite

Du nom de Leonhard Euler (1707 - 1783), mathématicien suisse.\
La méthode d'Euler explicite est la méthode la plus simple et la plus fréquemment enseignée.\
Ici, on prend $`\hat{f_i} = f(y_i)`$\
Autrement dit,

$$
\begin{cases}
y_0 = y^0 \\
\forall i \in \{0, \dots, n - 1\}, y_{i + 1} = y_i + h f(y_i)
\end{cases}
$$

La méthode d'Euler explicite

## Méthodes de Runge-Kutta

Du nom de Carl Runge (1856 - 1927) et Wilhelm Martin Kutta 1867 - 1944), mathématiciens allemands.

### Méthode de Runge-Kutta d'ordre 2

À venir.

### Méthode de Runge-Kutta d'ordre 4

À venir.

## Équation test de Dahlquist

Du nom de Germund Dahlquist (1925 - 2005), mathématicien suédois.\
Une équation test de Dahlquist s'écrit $`y'(t) = \lambda y(t), \lambda \in \mathbb{C}`$\
Il s'agit d'un type d'équation très couramment utilisé pour tester la stabilité de schémas numériques d'intégration. En l'occurence, on traitera le problème de Cauchy suivant :

$$
\begin{cases}
y'(t) = - y(t) \\
y(0) = 1
\end{cases}
$$

