# CLAUDE.md — Contexte du projet

## Qui / quoi
- L'utilisateur suit une **formation Python en ligne chez Belivemy** (dans le cadre de son parcours, dossier `Cursus 42/Millestone 2`).
- Tout le code de ce dossier est **écrit par l'utilisateur au fil de son apprentissage** : ce sont des exercices et des essais, pas un produit fini.
- Langue de travail : **français**. Répondre en français.
- L'utilisateur **n'est pas débutant en programmation** (vient du cursus 42 / C) : il débute seulement en Python. Réponses **brèves**, centrées sur ce qui est propre à Python ; ne pas réexpliquer les bases de la programmation ni les outils qu'il maîtrise déjà (flake8, éditeur…).

## Rôle de Claude
- Aider pas à pas : expliquer les notions, les erreurs (ex. flake8) et les commandes, sans faire les exercices à la place de l'utilisateur sauf demande explicite.
- Respecter le style **PEP 8 / flake8** (le code est vérifié avec flake8).
- Environnement : Windows, VS Code. Lancer un script avec `python fichier.py` (ou `py`) ; `python3` n'existe pas sur cette machine.

## Le README.md = fil conducteur
- `README.md` (actuellement dans `Le_debut/README.md`) sert de **fil conducteur de la formation** : la liste des notions vues, dans l'ordre.
- Quand l'utilisateur dit **« écris cette notion sur README »** (ou équivalent) :
  - ajouter **une seule ligne** par notion, format : `- [ ] **N. Titre** : résumé très court.` (pas de bloc de code, pas de sous-liste) ;
  - le README doit rester **rapide à lire** : l'utilisateur a trouvé la première version trop développée ;
  - **ne pas développer** : l'utilisateur demandera plus tard à Claude Desktop de développer chaque point (la case `[ ]` = à développer).
- Ne pas réécrire ni supprimer les entrées existantes du README sans demande.

## Historique des demandes
Garder ici une trace courte des demandes importantes (date + demande).

- 2026-12-08 : comment lancer un programme Python (`python main.py`).
- 2026-12-08 : erreur flake8 de newline (W292 : pas de retour à la ligne final / W391 : ligne vide en trop à la fin).
- 2026-12-08 : création de ce CLAUDE.md et mise en place du README comme fil conducteur.
- 2026-12-08 : README notion 1 — différence entre `print` et `input`.
- 2026-12-08 : README notion 2 — commentaires (`#`) ; notion 3 — indentation (essentiel).
- 2026-12-08 : README raccourci (une ligne par notion) ; notion 4 — variables.
- 2026-12-08 : README notion 5 — concaténation / f-string.
- 2026-12-08 : README notion 6 — types d'affectation (simple, parallèle, multiple).
- 2026-12-08 : README notion 7 — conventions de nommage des variables.
- 2026-12-09 : README notions 8 à 10 — types natifs, conversion de types, caractères d'échappement.
- 2026-12-09 : README notion 11 — opérateurs arithmétiques.
- 2026-12-09 : README notion 12 — méthodes de chaînes (casse, replace, strip).
- 2026-12-09 : arrondir à 2 décimales (`round(x, 2)` / `f"{x:.2f}"`).
- 2026-12-10 : correction flake8 E501 (ligne trop longue) dans `Le_debut/exercice.py` : f-string coupée en plusieurs morceaux entre parenthèses.
- 2026-12-10 : README notion 13 — arrondi.
- 2026-12-10 : `.vscode/settings.json` proposé puis **supprimé par l'utilisateur** : ne pas créer/modifier sa config d'éditeur sans demande (il utilise Tab = tabulation pour la norminette en C).
- 2026-12-10 : l'utilisateur ne code plus en C ; il a réglé lui-même VS Code globalement : Tab = 4 espaces.
- 2026-12-10 : README notions 14 — conditions (`if`/`else`, comparaisons) ; 15 — normaliser une saisie avec `.lower()`.
- 2026-12-10 : README notion 16 — `elif`.
- 2026-12-10 : README notions 17 — condition ternaire ; 18 — opérateurs logiques. Réindentation de `Python_et_logique.py` en 4 espaces (à sa demande).
- 2026-12-10 : README notion 19 — méthodes de test (`isdigit`…), `count`, chaînage ; réindentation de la suite de `Python_et_logique.py`.
- 2026-12-10 : correction des commentaires `iscapitalize` (n'existe pas) et `count` ; README notion 20 — `not`.
- 2026-12-10 : README section « Part 2 » : notions 21 — modules/`import` ; 22 — constantes en MAJUSCULES ; 23 — `random.randint`. (Le README est à la racine, pas dans `Le_debut/`.)
- 2026-12-10 : README sous-partie « Listes » : notions 24 à 27 (création/index, modification, slicing, listes imbriquées).
- 2026-12-11 : README notions 28 à 30 (fonctions utiles sur les listes, `shuffle`/`choice`, `join`/`split`) ; correction de `Part_2/utils_function_list.py` (E501, W292, commentaires).
- 2026-12-11 : README « Part 3 » boucles : notions 31 (`for`) et 32 (`range`/`len`) ; correction de `Part_3/les_boucles.py` (indentation 4 espaces, W292).
- 2026-12-11 : README notion 33 — `while` ; réindentation du bloc `while` de `Part_3/les_boucles.py`.
- 2026-12-11 : README notions 34 — `break`/`continue` ; 35 — `pass` ; correction de `Part_3/les_boucles.py` (indentation, E225, W292, commentaires).
- 2026-12-11 : README notion 35 réécrite : différence `pass` / `continue`.
- 2026-12-11 : README notion 36 — `for`/`else` ; correction de `Part_3/les_boucles.py` (indentation, E501, W292).
- 2026-12-11 : README sous-partie « Compréhensions de liste » : notions 37 à 39 (compréhension, filtre `if`, déballage dans `for`) ; liste `eleves` reformatée (une ligne par élève).
- 2026-12-11 : README notion 40 — `any`/`all` ; liste `eleves` reformatée à nouveau (écrasée par une sauvegarde de l'éditeur).
- 2026-12-11 : installation de flake8 (`python -m flake8`, hors PATH) ; README « Bibliothèques externes » : notions 41 (`pip` / Faker) et 42 (variable `_`) ; correction de `Part_3/test_faker.py` (E111, W292).
- 2026-12-11 : README notion 43 — `fake.unique` (Faker).
- 2026-12-11 : exercices `Part_3` (meilleur élève, moyenne du bac, générateur de mot de passe) ; ajout en tête du README d'un « Mémo C → Python » (tableau de comparaison, à sa demande).
- 2026-12-12 : README « Part 4 » fonctions : notion 44 — `def` (déclaration / appel).
- 2026-12-12 : README notion 45 — arguments nommés ; correction de `Part_4/function.py` (E111, E305, W292). Règle posée : « nouveau concept » = corriger le fichier si besoin + ajouter au README, sans demander.
- 2026-12-12 : README notion 46 — portée / `global` ; correction de `Part_4/function.py` (indentation, E302, E305, W292, commentaire local/global).
- 2026-12-12 : README notion 47 — `return` ; `Part_4/function.py` : 2e bloc renommé (`total`, `ajouter_cinq_return`) pour garder le bloc `global` comme trace, double appel remplacé par un déballage, flake8.
- 2026-12-12 : README notion 48 — docstrings ; correction de la docstring de `ajouter_cinq_return` (indentation → IndentationError, `Args` mis à jour : `valeur`, `Returns` : tuple).
- 2026-12-12 : nouveau fichier `Part_4/advanced_function.py` ; README notion 49 — `*args` ; corrections flake8 (E111, W293, E305, W292) et docstring.
- 2026-12-12 : README notion 50 — `**kwargs` (à approfondir plus tard, dictionnaires pas encore vus) ; corrections flake8 de `Part_4/advanced_function.py`.
- 2026-12-12 : README notion 51 — valeurs par défaut ; `Part_4/advanced_function.py` : 2e `dire_bonjour` renommé `dire_bonjour_defaut` (doublon), flake8.
- 2026-12-12 : nouveau fichier `Part_4/annotation_de_type.py` ; README notions 52 — annotations de type, 53 — mypy (install/usage) ; corrections flake8, snake_case, `print(f())` sur une fonction `-> None`. mypy pas encore installé.
- 2026-12-12 : exercice `Part_4/exercice1.py` (chiffre de César) : entête stylé créé ; l'utilisateur ne veut pas d'indice pour l'instant.
- 2026-12-12 : entête de `exercice1.py` affiché par `print` ; l'utilisateur garde la version Unicode (╔═╗) : son terminal VS Code l'affiche bien (le plantage cp1252 venait seulement du shell de Claude).
- 2026-12-12 : exercice chiffre de César (`Part_4/exercice1.py`) terminé par l'utilisateur, guidé pas à pas (index de liste, `not in`, `.lower()`, index négatifs, `return` plutôt que `print`, E128).
- 2026-12-12 : README notion 54 — couleurs ANSI ; ajoutées dans `Part_4/exercice1.py` (constantes ROUGE/VERT/JAUNE/CYAN/GRAS/RESET, vues dans la correction).
- 2026-12-12 : exercice pendu (`Part_4/pendu.py` + `Part_4/module.py` : dico Faker, LOGO, couleurs). Guidé pas à pas ; accents gérés avec `str.maketrans`/`translate` ; effacement console `os.system("cls")` (Replit du prof non dispo). Code réorganisé par Claude à sa demande (sections, constantes en MAJUSCULES, message stocké et affiché au tour suivant). Reste : vies, victoire/défaite, dessin du pendu.
- 2026-12-12 : pendu terminé — dessins `PENDU` (8 étapes) générés par Claude dans `Part_4/module.py` à sa demande et branchés dans `pendu.py` ; fonction `jouer()` + boucle rejouer [y/N].
- 2026-12-12 : README section « Exercices Part 4 » : notions 55 à 60 (index négatifs, from import, liste * n, maketrans/translate, os.system cls, pièges). Code des exercices conservé sur GitHub par l'utilisateur.
- 2026-12-12 : README « Part 5 » dictionnaires : notions 61 à 64 (dict, `.get()`, vider, imbrication) ; correction de `Part_5/Les_dictionnaires.py` (E501, W292, indentation 4 espaces).
- 2026-12-12 : README notion 65 — parcourir un dico (`keys`/`values`/`items`) ; correction de `Part_5/key.py` (E111, W292, indentation 4 espaces).
- 2026-12-12 : README notion 66 — modifier / ajouter une clé ; correction de `Part_5/key.py` (E111, W292).
- 2026-12-12 : README notion 67 — supprimer une clé (`del`, `pop`) ; `Part_5/key.py` revenu en 2 espaces (collage depuis le cours ?) → réindenté en 4, E111, W292.
- 2026-12-12 : README notion 68 — tuples ; `Part_5/les_tuples.py` : variable `tuple` renommée `mon_tuple` (masquait la fonction native), W292.
- 2026-12-12 : README notion 69 — muable / immuable ; correction de `Part_5/objt_immuable.py` (E114, E116, E501, W292, commentaires sur `lower()`).
- 2026-12-13 : README — section « Packages à installer » ajoutée en tête (Faker, flake8, mypy).
- 2026-12-13 : README « Part 6 » POO : notions 70 — classe / objet ; 71 — `__init__` / `self` ; 72 — attributs / méthodes. `Part_6/class.py` déjà propre (flake8 OK).
- 2026-12-13 : README notion 73 — appeler une méthode (`objet.methode()` = `Classe.methode(objet)`) ; `Part_6/class.py` flake8 OK.
- 2026-12-13 : README notions 74 — attribut de classe ; 75 — `@classmethod` / `cls` ; 76 — `@staticmethod`. `Part_6/class.py` : E501 corrigé (f-string coupée), « construite » → « construit », commentaire `@classmethod` corrigé.
- 2026-12-13 : README notion 77 — `__str__`. `Part_6/class.py` : corrections précédentes réécrites par l'utilisateur en suivant le cours → réappliquées + E501 du `__str__`. L'utilisateur code au fil de la vidéo : des `print` supprimés ou des corrections écrasées sont normaux, ne pas le signaler, juste recorriger.
- 2026-12-13 : nouveau fichier `Part_6/heritage.py` ; README notions 78 — héritage ; 79 — `super()`. Correction E501 (paramètres du `__init__` de `Chat` sur 2 lignes).
- 2026-12-13 : README notion 80 — une classe par fichier. Fichiers d'héritage (`heritage.py`, `animal.py`, `chat.py`, `chien.py`, `main.py`) déplacés à sa demande dans `Part_6/heritage/` ; `class.py` reste dans `Part_6/`. E501 corrigé dans `chat.py`.
- 2026-12-13 : README notion 81 — redéfinir une méthode (+ `super().manger()`). `heritage/chat.py` : E501 recorrigé.
- 2026-12-13 : exercice « Qui veut gagner des millions » (`Part_6/Qui-veut-gagner-des-millions.py/`, un dossier) : `question.py` (30 questions fournies) formaté pour flake8 → 60 E501 corrigés par script (chaînes coupées entre parenthèses), données vérifiées identiques.
- 2026-12-13 : quiz (dossier renommé `Qui-veut-gagner-des-millions/`, données dans `questions.py`, classe dans `question.py`) : affichage des objets expliqué (`__str__` vs `__init__`, liste → `__repr__`), boucle laissée à l'utilisateur. `ascii.py` (LOGO) : W291/W293 (espaces en fin de ligne) + E501 (« GAGNER DES » 80 car. → écart réduit d'un espace).
