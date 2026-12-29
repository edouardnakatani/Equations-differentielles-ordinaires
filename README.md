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

La méthode d'Euler explicite choisit donc $'\hat{f_i} = f(y_i)'$ pour approcher la valeur moyenne de $'y' = f(y)'$ sur le segment $'[t_i, t_{i + 1}]'$\
Puisque l'on utilise donc la valeur de $'f'$ à gauche du segment, la méthode d'Euler explicite est l'analogue de la méthode des rectangles à gauche pour le calcul d'intégrales.

## Méthodes de Runge-Kutta

Du nom de Carl Runge (1856 - 1927) et Wilhelm Martin Kutta (1867 - 1944), mathématiciens allemands.

### Méthode de Runge-Kutta d'ordre 2

Dans la méthode de Runge-Kutta d'ordre 2, on cherche à approcher la valeur moyenne de $'f \circ y'$ sur le segment $'[t_i, t_{i + 1}]'$ par la valeur de $'f \circ y'$ en $'\displaystyle t_{i + \frac{1}{2}} = \frac{t_i + t_{i + 1}}{2}'$, c'est-à-dire au milieu du segment $'[t_i, t_{i + 1}]'$\
Ne connaissant pas $'y(t_{i + \frac{1}{2}})'$ (que l'on notera $'y_{i + \frac{1}{2}}'$), la première étape consiste à en donner une valeur approchée.\
Pour cela, on utilise la méthode d'Euler explicite, c'est-à-dire $'\displaystyle y_{i + \frac{1}{2}} = y_i + \frac{h}{2} f(y_i)'$\
Puis on utilise $'\hat{f_i} = f(y_{i + \frac{1}{2}})'$ d'où

$$
\begin{cases}
y_0 = y^0 \\
\displaystyle \forall i \in \{0, \dots, n - 1\}, y_{i + 1} = y_i + h f(y_i + \frac{h}{2} f(y_i))
\end{cases}
$$

### Méthode de Runge-Kutta d'ordre 4

Enfin, la méthode de Runge-Kutta d'ordre 4 construit $'\hat{f_i}'$ à partir de plusieurs estimations de la valeur de $'f \circ y'$ à gauche, au milieu et à droite du segment $'[t_i, t_{i + 1}]'$

À gauche du segment (en $'t_i'$), on prend $'k_1 = f(y_i)'$ comme dans la méthode d'Euler explicite.\
Au milieu du segment (en $'t_{i + \frac{1}{2}}'$), on prend $'\displaystyle k_2 = f(y_i + \frac{h}{2} k_1) = f(y_i + \frac{h}{2} f(y_i))'$ comme dans la méthode de Runge-Kutta d'ordre 2.\
Cette valeur est réutilisée afin de donner une nouvelle estimation de $'f \circ y'$ en $'t_{i + \frac{1}{2}}'$ qui est $'\displaystyle k_3 = f(y_i + \frac{h}{2} k_2) = f(y_i + \frac{h}{2} f(y_i + \frac{h}{2} f(y_i)))'$
$'k_3'$ est lui-même utilisé à droite du segment (en $'t_{i + 1}'$), avec $'\displaystyle k_4 = f(y_i + h k_3) = f(y_i + h f(y_i + \frac{h}{2} f(y_i + \frac{h}{2} f(y_i))))'$

$'\hat{f_i}'$ est la moyenne pondérée des $'k_j'$ avec les coefficients $'\displaystyle (\frac{1}{6}, \frac{1}{3}, \frac{1}{3}, \frac{1}{6})'$, c'est-à-dire $'\displaystyle \hat{f_i} = \frac{k_1 + 2 k_2 + 2 k_3 + k_4}{6}'$\
Ainsi,

$$
\begin{cases}
y_0 = y^0 \\
\displaystyle \forall i \in \{0, \dots, n - 1\}, k_{i, 1} = f(y_i) ; k_{i, 2} = f(y_i + \frac{h}{2} k_{i, 1}) ; k_{i, 3} = f(y_i + \frac{h}{2} k_{i, 2}) ; k_{i, 4} = f(y_i + h k_{i, 3}) \\
\displaystyle y_{i + 1} = y_i + h \frac{k_{i, 1} + 2 k_{i, 2} + 2 k_{i, 3} + k_{i, 4}}{6}
\end{cases}
$$

## Équation test de Dahlquist

Du nom de Germund Dahlquist (1925 - 2005), mathématicien suédois.\
Une équation test de Dahlquist s'écrit $'y'(t) = \lambda y(t), \lambda \in \mathbb{C}'$\
Il s'agit d'un type d'équation très couramment utilisé pour tester la stabilité de schémas numériques d'intégration. En l'occurence, on traitera le problème de Cauchy suivant :

$$
\begin{cases}
y'(t) = - y(t) \\
y(0) = 1
\end{cases}
$$

dont la solution est $`\displaystyle \forall t \in \mathbb{R}, y(t) = e^{- t}`$\
Nos 3 méthodes (Euler explicite, Runge-Kutta d'ordre 2, Runge-Kutta d'ordre 4) sont évaluées sur cette équation test.

## Résolution numérique

On résoud numériquement l'équation test de Dahlquist sur le segment $'[0, 5]'$ avec un pas $'h = 0.5'$, autrement dit le segment comporte $'10'$ subdivisions.\
On représente ci-dessous la solution analytique et la solution approchée ainsi que l'erreur dans le cas de la méthode d'Euler.

![alt text](Comparaison_Euler.png)
![alt text](Erreur_Euler.png)

En augmentant le nombre de subdivisions (donc en diminuant le pas), on constate que l'erreur commise diminue quelle que soit la méthode. (Le graphique ci-dessous comporte une échelle logarithmique sur ses deux axes.)

![alt text](Erreur_subdivisions.png)

Cela ne constitue pas une démonstration, mais on remarque que lorsque le pas est divisé par 10 (lorsque l'on fait passer le nombre de subdivisions de $'100'$ à $'1000'$, l'erreur maximale est divisée par environ $`10 = 10^1`$ dans le cas de la méthode d'Euler et par environ $`100 = 10^2`$ et $`10000 = 10^4`$ dans le cas des méthodes de Runge-Kutta d'ordre 2 et 4 respectivement.\
On retrouve ainsi le fait que la méthode d'Euler est une méthode dite d'ordre $`1`$ et que les méthodes de Runge-Kutta d'ordre 2 et 4 sont des méthodes d'ordre... $`2`$ et... $`4`$ respectivement !
