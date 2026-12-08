# SIGMA · Geometry & Random Walks

![CSU–Ω Research Lab](https://raw.githubusercontent.com/Chaloux666/michael-chaloux-stark/main/assets/csu-omega-banner.svg)

**A bounded angular random walk, with deterministic seeded experiments.**

[Research Lab](https://github.com/Chaloux666/michael-chaloux-stark) · [Project atlas](https://github.com/Chaloux666/michael-chaloux-stark/blob/main/research/PROJECTS.md) · [Related research](https://github.com/Chaloux666/michael-chaloux-stark/blob/main/research/GEOMETRY.md) · [Reproducibility](https://github.com/Chaloux666/michael-chaloux-stark/blob/main/research/METHOD.md)

## Historical project description

Projet de recherche expérimental. Attribution historique : Michael Chaloux Stark.

## État réel

Le prototype public actuel produit une marche aléatoire angulaire dans le plan. Le nom historique `generate_fractal` est conservé pour compatibilité. Aucun calcul de dimension fractale, système sentient, processeur quantique ou simulation cosmique qualifiée n'est fourni. Les ambitions de recherche initiales restent consultables dans [la version historique](https://github.com/Chaloux666/SIGMA/blob/8b8a5342db390b00fa90e9553a7f9b60664b12ae/README.md).

Chaque pas est un vecteur unitaire choisi parmi trois directions (0, π/3, −π/3). L'abscisse croît strictement à chaque pas : il ne s'agit pas d'un générateur de fractale auto-similaire démontrée. La graine optionnelle permet de répéter une réalisation dans un même environnement NumPy. Le nombre d'itérations est borné entre 0 et 1 000 000.

## Reproduction

Python 3 et NumPy ; Matplotlib uniquement pour la visualisation.

```sh
python -m pip install numpy matplotlib
python -m unittest -v test_fractal_generator
python src/fractal_generator.py
```

Six tests ont réussi localement pendant la correction du 27 novembre 2026 : reproductibilité par graine, nombre de points et norme des pas, zéro, borne, entrée négative et types invalides. Aucun résultat de dimension fractale ni benchmark de performance n'est revendiqué. Les dépendances ne sont pas figées ; une reproduction scientifique stricte exige un environnement verrouillé.

## Recherche proposée

Mesurer la dimension de boîte sur plusieurs échelles avec incertitude, comparer à des marches aléatoires et à une fractale de référence ; distinguer la géométrie apparente, la dimension asymptotique et la résolution numérique. Aucun contenu provenant d'un dépôt privé n'est publié ici.


## Research collaboration

Explore the [public reference lab](https://github.com/Chaloux666/michael-chaloux-stark/tree/main/lab) and the [evidence ledger](https://github.com/Chaloux666/michael-chaloux-stark/blob/main/research/EVIDENCE.md). Contributions should identify an exact statement, test, baseline and limitation. This link does not merge repositories or transfer licenses.

## Qualification CI proposée — 8 décembre 2026

La suite comprend neuf tests : les six contrôles historiques et trois contrôles supplémentaires (progression strictement croissante, valeurs finies et pas unitaires à tolérance absolue ; isolation de l'état global du générateur lors d'un appel avec graine ; types scalaires NumPy). Le workflow exécute ces tests sur Python 3.12 et 3.13 avec NumPy 2.2.6, refuse les tests ignorés et vérifie les dépendances installées. Les résultats de CI doivent être consultés sur le commit exact avant fusion. Ce verrouillage de version n'est pas un verrouillage cryptographique de toutes les distributions. Matplotlib reste facultatif et hors qualification. Aucun benchmark ni résultat de dimension fractale nouveau n'est revendiqué.

```sh
python -m pip install numpy==2.2.6
python -m unittest -v test_fractal_generator
```

## Vectorized reference implementation

`generate_fractal_fast(n, seed=42)` is an opt-in seeded implementation. The historical API is unchanged. CI compares outputs and geometric invariants; `python -m benchmark_sigma` records five alternating timing samples per size and traced allocation peaks. No universal speed claim.
