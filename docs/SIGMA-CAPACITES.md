# SIGMA — Capacités, singularité et preuves de qualification

**SIGMA est un SDK Python et NumPy de recherche pour les marches angulaires planes.** Sa particularité est de réunir un modèle mathématique minimal, une génération à graine explicite, un budget prévisionnel des tableaux et un oracle arithmétique indépendant. On peut donc examiner une trajectoire à deux niveaux. Le premier décrit les directions et les positions obtenues. Le second décrit la manière dont le calcul a été découpé, le volume des tableaux produits et les conditions de qualification du résultat. Le projet fait partie de CSU–Ω Research Lab. L’attribution du dépôt est Michael Chaloux Stark. La version étudiée ici est le candidat `csu-sigma 0.2.0rc1`.

## Le modèle et la lecture d’une trajectoire

À chaque pas, le générateur choisit l’une de trois directions, `0`, `+π/3` ou `−π/3`. Les vecteurs unitaires correspondants sont `(1, 0)`, `(1/2, √3/2)` et `(1/2, −√3/2)`. Une trajectoire de `n` pas comporte `n + 1` positions, origine comprise. Comme l’incrément horizontal vaut toujours `1` ou `1/2`, la coordonnée horizontale croît strictement lorsque `n > 0`. La coordonnée verticale peut monter, descendre ou rester constante. Cela donne une famille de chemins simple à expliquer et suffisamment structurée pour vérifier des invariants géométriques exacts. La portée scientifique de ce dossier est celle d’une marche stochastique sur ce réseau. Une étude de dimension fractale nécessiterait un modèle, une méthode d’estimation et des données propres à cette question. Le tapis de Sierpiński de SIGMA-FRACTAL est un exemple mathématique distinct.

La graine fixe le tirage dans l’environnement NumPy qualifié. Cela permet à deux expériences de partir des mêmes directions, puis de comparer leurs résultats sous des tailles de blocs ou des méthodes d’évaluation différentes. Une comparaison sérieuse conserve aussi la version de NumPy, la commande et le commit. Les sommes en virgule flottante peuvent varier légèrement quand leur regroupement change. Pour cette raison, la qualification compare la trajectoire aux coordonnées attendues avec les tolérances numériques déclarées. La reproductibilité d’une trajectoire et l’identité octet pour octet d’une roue Python sont deux vérifications qui portent sur des objets différents.

## Trois interfaces et leur usage

`generate_fractal` conserve l’interface historique avec deux listes. Ce chemin évalue les pas en boucle et peut recevoir une graine. Sans graine, il utilise l’état aléatoire NumPy global, ce qui fait partie du comportement historique. Il sert à relire les anciens exemples et à comparer des scénarios simples.

`generate_fractal_fast` reçoit une graine explicite et vectorise les tirages et les sommes avant de retourner deux listes. Il est adapté à un appelant qui consomme déjà cette représentation. La conversion finale en listes a un coût distinct de celui du calcul NumPy. Le benchmark des listes compare donc des interfaces produisant le même type de sortie.

`walk` reçoit une graine obligatoire et retourne deux tableaux NumPy et un reçu. Le calcul avance par blocs et écrit les résultats dans des tranches de tableaux préalloués. La dernière position d’un bloc sert de point de départ au suivant. Les tests de continuité et d’équivalence sont essentiels, car une erreur à cette frontière pourrait décaler toutes les positions suivantes. La commande installée `csu-sigma` utilise ce même chemin. Elle retourne un objet JSON avec le reçu et le point final, ce qui facilite les contrôles en CI ou dans un notebook.

```python
from sigma_csu import walk

x, y, receipt = walk(100_000, seed=42, budget_bytes=8 * 1024 * 1024)
print(receipt)
print(float(x[-1]), float(y[-1]))
```

## Contrat de ressources et intérêt de la segmentation

Le planificateur accepte de zéro à un million de pas. Pour deux tableaux de nombres à 64 bits, leur charge utile vaut `16 × (n + 1)` octets. Le modèle ajoute 4 096 octets fixes et une provision de 64 octets par pas du bloc courant. Le plan choisit un bloc compatible avec le budget restant et la limite `max_block`. Si le budget ne permet même pas d’allouer les sorties et le plus petit bloc requis, `walk` échoue avant de créer la trajectoire. Le reçu expose `iterations`, `block`, `output_bytes`, `estimated_payload_bytes` et le mode `empty`, `full` ou `segmented`.

La singularité pratique est de rendre le **choix de calcul observable**. On peut imposer une enveloppe de tableaux, expliquer pourquoi le moteur segmente et reprendre exactement le même cas lors d’un changement d’implémentation. La segmentation réduit la quantité de données temporaires qu’il faut manipuler pour un bloc. Les deux tableaux de sortie restent matérialisés sur toute la trajectoire. Le budget couvre une estimation de charge utile et de temporaires NumPy selon ce modèle. La mémoire totale d’un processus dépend aussi de l’interpréteur, des bibliothèques chargées, de l’allocateur et du reste de l’application. Pour une contrainte d’exploitation, il faut donc mesurer séparément la mémoire résidente dans le contexte d’usage.

## Un oracle entier pour contrôler le calcul flottant

Le réseau permet de retirer les fonctions trigonométriques de la référence de comparaison. On encode l’abscisse par `2x`, qui évolue de `2` ou de `1`. L’ordonnée est représentée par `2y/√3`, qui évolue de `0`, `1` ou `−1`. Les deux coordonnées peuvent ainsi être cumulées sous forme entière, puis converties à l’échelle attendue. Le benchmark multiplateforme utilise ce modèle indépendant pour comparer le chemin NumPy direct, le chemin segmenté et le chemin adaptatif. Le hachage du flux des directions permet également de distinguer une divergence de tirage d’une différence de calcul sur les mêmes directions.

Le bénéfice architectural est la séparation entre l’implémentation à évaluer et le mécanisme de vérification. Un test qui copie les mêmes fonctions trigonométriques et la même structure de boucle peut partager une erreur avec le programme testé. Une référence sur le réseau entier exerce une relation plus simple. La CI la combine avec des tests de graine, de budget, de frontières de blocs et de contrôle de l’état aléatoire, ainsi qu’avec quatre mutations ciblées. Ces mutations cherchent à vérifier que les tests détectent des défauts précis, par exemple la perte du report entre blocs ou l’acceptation d’une graine absente. Les garanties portent sur les cas exécutés et les hypothèses de ces protocoles.

## Résultats, coût et reproduction

Sur le rejeu Cloud x86-64 du commit `d9449d3`, avec Python 3.12.14 et NumPy 2.2.6, un million de pas ont donné des médianes d’environ **25,3 ms** pour la référence NumPy, **24,1 ms** en mode segmenté et **22,6 ms** en mode adaptatif. Les pics d’allocations tracées étaient respectivement proches de **32,0 Mo**, **16,1 Mo** et **28,8 Mo**. Sur le passage Python 3.13.5 du même dossier, le chemin segmenté a mesuré environ **27,2 ms**, contre **24,5 ms** pour la référence. Le bénéfice de mémoire tracée s’observe ici dans les deux passages, tandis que la latence varie avec la plateforme, la charge et les paramètres. Ces mesures sont des observations locales pour les sorties tableaux. [Résultats Cloud bruts](evidence/cloud-qualification-2026-12-11.json)

Le benchmark du commit `99ff1e5` a exercé neuf couples taille et graine. Il conserve pour chaque couple le hachage des directions et les sept mesures par moteur. Les exécutions distantes de cette qualification ont réussi pour Linux sur Python 3.12 et 3.13, ainsi que pour le rejeu de l’oracle sous macOS et Windows sur Python 3.13. Les deux derniers jobs qualifient le rejeu expérimental. La construction du paquet et le test de la CLI étaient dans les jobs Linux. Les sept tests d’alignement des dépendances s’ajoutent aux 21 tests fonctionnels sur la branche de qualification. La précédente comparaison Cloud avait retrouvé quatre roues identiques avec la même époque de construction sur les deux versions Python et obtenu le point final `[667.0, -5.19615242270663]` pour 1 000 pas et la graine 42. L’empreinte de cette roue est disponible dans le reçu JSON de cette expérience. Une roue reconstruite avec une autre époque de construction peut recevoir une autre empreinte. [Rejeu Linux brut](evidence/linux-lattice-replay-2026-12-11.json) · [Qualification multiplateforme](https://github.com/Chaloux666/SIGMA/actions/runs/48775552662)

Depuis un checkout daté de la révision que l’on souhaite qualifier, la procédure Linux suivante installe les dépendances verrouillées, construit la roue et exerce la CLI. Les commandes de benchmark produisent des fichiers d’évidence dans le répertoire courant.

```sh
python3.13 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: --require-hashes -r ci-pip.lock
python -m pip install --only-binary=:all: --require-hashes -r ci-linux-x86_64.lock
python -m tools.verify_dependency_alignment
python -m unittest discover -s tools -v
python -m unittest discover -v
export SOURCE_DATE_EPOCH=$(git log -1 --format=%ct)
python -m pip wheel --no-deps --no-build-isolation -w dist .
python -m pip install --no-deps dist/csu_sigma-0.2.0rc1-py3-none-any.whl
csu-sigma --steps 1000 --seed 42
python -m benchmark_platform
```

SIGMA se distingue ainsi par un lien vérifiable entre sa géométrie, son exécution et ses mesures. Le modèle entier donne un moyen de détecter une divergence, la segmentation donne un levier de ressources, et les reçus permettent de relier un résultat à une version précise. Cette combinaison soutient des expériences reproductibles et des comparaisons d’optimisation, avec un périmètre scientifique clairement défini. Le dossier technique et ses résultats sont publiés dans Git. Le dépôt indique actuellement un candidat de recherche et l’absence de licence générale déclarée. Les décisions de licence et de distribution du paquet sont consignées dans le [dossier de publication](../PUBLICATION-RECORD.md).
