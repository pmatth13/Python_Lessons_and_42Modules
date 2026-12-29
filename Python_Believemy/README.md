# Formation Python — Belivemy

Fil conducteur : notions vues, dans l'ordre (à développer plus tard).

## Packages à installer

| Package | Rôle | Installation |
|---|---|---|
| `Faker` | Génère de fausses données (Part 3, Part 4 : pendu) | `python -m pip install Faker` |
| `flake8` | Vérifie le style PEP 8 | `python -m pip install flake8` |
| `mypy` | Vérifie les annotations de type (Part 4) | `python -m pip install mypy` |

Tout en une fois : `python -m pip install Faker flake8 mypy`. Les autres modules utilisés (`random`, `os`, `sys`) font partie de Python.

## Mémo C → Python

| C | Python |
|---|---|
| `{ }` délimitent les blocs | `:` + indentation de 4 espaces |
| `int i = 0;` | `i = 0` (pas de type, pas de `;`) |
| `// commentaire` | `# commentaire` |
| `printf("%d\n", x);` | `print(f"{x}")` (retour à la ligne automatique) |
| `scanf` | `input()` → toujours un `str`, convertir avec `int()` / `float()` |
| `&&` `\|\|` `!` | `and` `or` `not` |
| `i++` | `i += 1` (pas de `++`) |
| `a / b` entre `int` | `a // b` (`/` donne toujours un `float`) |
| `c ? a : b` | `a if c else b` |
| `1` / `0`, `NULL` | `True` / `False`, `None` |
| `i = 0; while (i < n) { ...; i++; }` | `for _ in range(n):` |
| `while (i < len) { tab[i] ... }` | `for i in range(len(tab)):` |
| `x = tab[i]` dans un `while` | `for x in tab:` |
| fonction `void` qui modifie un tableau | méthode qui modifie sur place et renvoie `None` (`shuffle`, `sort`, `append`) |

Choix de boucle : nombre de tours ou liste connus → `for` ; sinon (saisie valide, jeu en cours) → `while`.

## Notions

- [ ] **1. `print` / `input`** : `print()` affiche, `input()` demande une saisie (toujours un `str`).
- [ ] **2. Commentaires** : `#` en début de ligne (Ctrl + / dans VS Code).
- [ ] **3. Indentation** : 1re ligne en colonne 0, bloc après `:` indenté de 4 espaces.
- [ ] **4. Variables** : `nom = valeur`, pas de déclaration de type (ex. `age = 20`).
- [ ] **5. Concaténation / f-string** : `"Bonjour " + nom` ou `f"Bonjour {nom}"` (variables entre `{}`).
- [ ] **6. Types d'affectation** : simple `a = 1`, parallèle `a, b = b, a` (échange), multiple `a = b = c = 5`.
- [ ] **7. Conventions de nommage** : sensible à la casse, noms descriptifs en `snake_case`, pas de mot réservé (`if`, `for`…) ni de nom de fonction (`print`).
- [ ] **8. Types natifs** : `str`, `int`, `float`, `bool` ; `type(x)` donne le type ; `7_000_000_000` pour lire les grands nombres.
- [ ] **9. Conversion de types** : `str()`, `int()`, `float()` ; ex. `"Vous avez " + str(age)` (on ne concatène que des `str`).
- [ ] **10. Caractères d'échappement** : `\n` retour à la ligne, `\"` guillemet dans une chaîne.
- [ ] **11. Opérateurs arithmétiques** : `+ - * /`, `%` reste, `//` quotient, `**` puissance ; parenthèses pour les priorités.
- [ ] **12. Méthodes de chaînes** : `texte.methode()` ; casse `upper`, `lower`, `capitalize`, `title` ; `replace`, `strip` / `lstrip` / `rstrip`.
- [ ] **13. Arrondi** : `round(x, 2)` ou `f"{x:.2f}"` (garde les zéros).
- [ ] **14. Conditions** : `if` / `else`, imbrication par indentation ; comparaison `== != < <= > >=`.
- [ ] **15. Normaliser une saisie** : `input(...).lower()` pour comparer sans tenir compte de la casse (`"OUI"` → `"oui"`).
- [ ] **16. `elif`** : `if` / `elif` / `else`, conditions testées dans l'ordre, seul le 1er bloc vrai s'exécute.
- [ ] **17. Condition ternaire** : `x = A if condition else B` (un `if`/`else` sur une ligne).
- [ ] **18. Opérateurs logiques** : `and`, `or`, `not` (mots, pas `&&` `||` `!` comme en C).
- [ ] **19. Méthodes de test** : `isdigit`, `islower`, `isupper`, `istitle` → `bool` (ex. vérifier une saisie avant `int()`) ; `count("x")` compte les occurrences ; chaînage `texte.lower().count("x")`.
- [ ] **20. `not`** : inverse un booléen, ex. `if not numero.isdigit():` (= `!` en C).

## Part 2

- [ ] **21. Modules / `import`** : `import mes_donnees` importe un fichier `.py` du même dossier (sans `.py`) ; accès par `mes_donnees.NOM`.
- [ ] **22. Constantes** : valeur qui ne doit pas changer, nommée en MAJUSCULES `SNAKE_CASE` (ex. `NOMBRE_DE_JOUEURS = 2`) ; simple convention, Python ne l'interdit pas.
- [ ] **23. `random`** : `import random` ; `random.randint(a, b)` entier aléatoire, bornes **incluses** (ex. pile ou face avec `randint(0, 1)`).

### Listes

- [ ] **24. Créer / lire une liste** : `films = ["a", "b", "c"]` ; index à partir de 0, `films[-1]` = dernier, `films[-2]` = avant-dernier.
- [ ] **25. Modifier une liste** : `films[3] = "x"` remplace, `append(x)` ajoute à la fin, `pop(i)` supprime (et renvoie) l'élément `i`.
- [ ] **26. Slicing** : `films[debut:fin:pas]`, `fin` exclue ; ex. `films[2:5]`, `films[2:-1]`, `films[::2]` (un sur deux).
- [ ] **27. Listes imbriquées** : une liste peut contenir des listes, accès `films[0][2][1]`.
- [ ] **28. Fonctions utiles sur les listes** : `min`, `max`, `sorted(liste, reverse=True)` (nouvelle liste), `liste.index(x)`, `liste.count(x)`, `x in liste` → `bool`.
- [ ] **29. Listes et `random`** : `random.shuffle(liste)` mélange sur place, `random.choice(liste)` tire un élément au hasard.
- [ ] **30. `join` / `split`** : `", ".join(liste)` liste → chaîne ; `chaine.split(", ")` chaîne → liste.

## Part 3

### Boucles

- [ ] **31. Boucle `for`** : `for pays in liste:` parcourt chaque élément (variable = copie de l'élément, la modifier ne change pas la liste).
- [ ] **32. `range` / `len`** : `for i in range(len(liste)):` boucle sur les index (0 à `len - 1`) ; `liste[i] = ...` modifie la liste d'origine.
- [ ] **33. Boucle `while`** : `while condition:` répète tant que la condition est vraie ; souvent un booléen de contrôle (`jeu_en_cours = False` pour sortir) ; `i += 1` (pas de `++` en Python).
- [ ] **34. `break` / `continue`** : `break` sort de la boucle (utile avec `while True:`) ; `continue` passe directement au tour suivant.
- [ ] **35. `pass` vs `continue`** : `pass` ne fait rien, la suite du tour s'exécute quand même ; `continue` saute la suite du tour et passe au tour suivant.
- [ ] **36. `for` / `else`** : le bloc `else` d'une boucle s'exécute seulement si la boucle n'a pas été interrompue par `break` (ex. ajouter un élément s'il n'a pas été trouvé).

### Compréhensions de liste

- [ ] **37. Compréhension de liste** : `[eleve[0] for eleve in eleves]` crée une nouvelle liste en une ligne (remplace `liste = []` + `for` + `append`).
- [ ] **38. Compréhension avec filtre** : `[e for e in eleves if e[2] >= 14]` ne garde que les éléments où la condition est vraie.
- [ ] **39. Déballage dans un `for`** : `for prenom, nom, note in eleves:` donne un nom à chaque case d'une sous-liste (plus lisible que `eleve[0]`, `eleve[2]`).
- [ ] **40. `any` / `all`** : `any(...)` → `True` si au moins un élément est vrai, `all(...)` → `True` si tous le sont ; ex. `any(note >= 10 for note in notes)` (pas besoin de `[]`).

### Bibliothèques externes

- [ ] **41. `pip` / Faker** : `python -m pip install Faker` installe une bibliothèque externe ; `faker.Faker("fr_FR")` puis `fake.name()`, `fake.phone_number()`… génèrent des fausses données (ne pas nommer son fichier `faker.py`, il masquerait la bibliothèque).
- [ ] **42. Variable `_`** : `for _ in range(10):` quand la variable de boucle ne sert pas (convention : « valeur ignorée »).
- [ ] **43. `fake.unique`** : `fake.unique.phone_number()` garantit des valeurs sans doublon ; `UniquenessException` s'il n'en trouve plus (ex. `fake.unique.boolean()` au 3e appel) ; `fake.unique.clear()` remet à zéro.

## Part 4

### Fonctions

- [ ] **44. Fonctions (`def`)** : `def nom():` + bloc indenté, puis appel `nom()` ; pas de type ni de prototype, mais définie avant l'appel ; sans `return` elle renvoie `None`.
- [ ] **45. Arguments nommés** : `f(nom="Nicolas", prenom="Louis")` → l'ordre n'importe plus ; positionnels toujours avant les nommés ; paramètre = ce que la fonction attend, argument = ce qu'on lui donne.
- [ ] **46. Portée (scope) / `global`** : une variable créée dans une fonction est locale ; on peut lire une globale, mais pour la modifier il faut `global nombre` (sinon `UnboundLocalError`) ; à éviter, préférer paramètres + `return`.
- [ ] **47. `return`** : renvoie une valeur à l'appelant (fin de la fonction) ; `return a, b` renvoie un tuple → `x, y = f()` (un seul appel) ; remplace avantageusement `global`.
- [ ] **48. Docstrings** : `"""..."""` en 1re ligne du corps d'une fonction pour la documenter (résumé, `Args:`, `Returns:`), indentée comme le code ; lisible via `help(f)` ou `f.__doc__`.
- [ ] **49. `*args`** : `def f(*nombres):` accepte un nombre variable d'arguments positionnels, reçus dans un tuple ; un paramètre placé après `*nombres` devient nommé obligatoire (`f(1, 2, arrondi=0)`).
- [ ] **50. `**kwargs`** : `def f(**kwargs):` accepte un nombre variable d'arguments nommés, reçus dans un dictionnaire ; `kwargs.get("pseudo")` renvoie la valeur ou `None` si absente (à approfondir plus tard).
- [ ] **51. Valeurs par défaut** : `def f(sexe, pseudo="Inconnu"):` → `pseudo` devient facultatif ; les paramètres avec défaut se placent après ceux sans défaut.
- [ ] **52. Annotations de type** : `def f(a: float, b: float = 5) -> None:` et `prenom: str = "Elon"` ; purement indicatives (Python ne les vérifie pas à l'exécution) ; espaces autour du `=` quand le paramètre est annoté.
- [ ] **53. mypy** : vérificateur de types statique (comme un linter) ; installation `python -m pip install mypy`, utilisation `python -m mypy fichier.py` (ou un dossier).

### Couleurs dans le terminal

- [ ] **54. Couleurs ANSI** : séquences `"\033[XXm"` interprétées par le terminal (`31` rouge, `32` vert, `33` jaune, `36` cyan, `1` gras) ; toujours finir par `"\033[0m"` (reset) ; pratique en constantes + f-string : `print(f"{ROUGE}Erreur{RESET}")`.

### Exercices Part 4 (César, pendu)

- [ ] **55. Index négatifs** : `liste[-1]` = dernier élément, `liste[-3]` = 3e en partant de la fin (pas de débordement comme en C).
- [ ] **56. `from module import X`** : `import module` → `module.X` ; `from module import X` → `X` directement ; le module doit être dans le dossier du script.
- [ ] **57. Multiplier une liste** : `["_"] * 5` → `['_', '_', '_', '_', '_']` (comme `"_" * 5` pour une chaîne).
- [ ] **58. `maketrans` / `translate`** : `t = str.maketrans("éè", "ee")` puis `mot.translate(t)` remplace plusieurs caractères d'un coup (ex. retirer les accents).
- [ ] **59. Effacer la console** : `import os` puis `os.system("cls")` (Windows) / `"clear"` (Linux, Mac).
- [ ] **60. Pièges vus** : `print()` renvoie `None` (ne pas faire `x = print(...)`) ; `a != b in c` = comparaisons enchaînées ; `return` quitte la fonction tout de suite (`break` ne quitte que la boucle).

## Part 5

### Dictionnaires

- [ ] **61. Dictionnaire (`dict`)** : `d = {"nom": "Obama", "age": 50}` → paires clé : valeur, accès par clé `d["nom"]` (pas par index) ; dans une f-string, guillemets différents : `f"{d['nom']}"`.
- [ ] **62. `.get()`** : `d["pseudo"]` → `KeyError` si la clé n'existe pas ; `d.get("pseudo")` → `None` (ou `d.get("pseudo", "Inconnu")` pour une valeur par défaut).
- [ ] **63. Vider un dictionnaire** : `d = {}` (nouveau dico vide) ou `d.clear()` (vide le dico existant).
- [ ] **64. Imbrication listes / dicos** : `d["adresse"]["pays"]` (dico dans un dico) ; `utilisateurs[0]["prenom"]` (liste de dicos).
- [ ] **65. Parcourir un dico** : `for cle in d:` → les clés ; `d.keys()` / `d.values()` / `d.items()` → clés, valeurs, paires ; `for cle, valeur in d.items():` (déballage) ; liste de dicos → boucle imbriquée.
- [ ] **66. Modifier / ajouter une clé** : `d["age"] = 57` → modifie la valeur si la clé existe, sinon l'ajoute ; imbriqué : `utilisateurs[0]["age"] = 57`.
- [ ] **67. Supprimer une clé** : `del d["metier"]` (`KeyError` si absente) ; `d.pop("metier")` supprime et renvoie la valeur (`d.pop("metier", None)` pour éviter l'erreur).

### Tuples

- [ ] **68. Tuple** : `t = ("Iron Man", 50, True)` → comme une liste (index, slicing, `len`) mais non modifiable et de taille fixe (`TypeError`) ; plus léger en mémoire ; un seul élément : `(1,)` ; ne pas nommer une variable `tuple`, `list`, `dict`…

### Objets muables / immuables

- [ ] **69. Muable / immuable** : tout est objet ; muables (modifiables sur place) : `list`, `dict` → `panier.append(...)` modifie la liste ; immuables : `str`, `int`, `float`, `bool`, `tuple` → `nom.lower()` renvoie une nouvelle chaîne, il faut réaffecter : `nom = nom.lower()`.

## Part 6

### Programmation orientée objet

- [ ] **70. Classe / objet** : `class Utilisateur:` définit un modèle (≈ une `struct` C qui a aussi ses fonctions) ; `elon = Utilisateur("Elon", "...")` crée un objet (une instance) ; nom de classe en `PascalCase`.
- [ ] **71. `__init__` / `self`** : `__init__` est appelée automatiquement à la création de l'objet ; `self` = l'objet en cours, 1er paramètre de chaque méthode, jamais passé à l'appel ; `self.pseudo = pseudo` crée un attribut.
- [ ] **72. Attributs / méthodes** : `elon.personnes_suivies += 1` lit ou modifie l'attribut d'un objet, chaque objet a ses propres valeurs ; une méthode = une fonction définie dans la classe.
- [ ] **73. Appeler une méthode** : `def ajouter_un_nouvel_abonne(self):` puis `elon.ajouter_un_nouvel_abonne()` ; c'est un raccourci pour `Utilisateur.ajouter_un_nouvel_abonne(elon)` → Python passe l'objet en `self` (la méthode modifie ainsi `self.abonnes` de cet objet).
- [ ] **74. Attribut de classe** : variable déclarée dans la classe, hors `__init__` (`nombre_voitures_crees = 0`) → partagée par tous les objets ; on la modifie via la classe : `Voiture.nombre_voitures_crees += 1`.
- [ ] **75. `@classmethod` / `cls`** : méthode qui reçoit la classe (`cls`) au lieu de l'objet (`self`) ; sert souvent de constructeur prêt à l'emploi : `return cls("tesla", ...)` puis `Voiture.tesla_model_3()`.
- [ ] **76. `@staticmethod`** : méthode sans `self` ni `cls`, simple fonction rangée dans la classe ; appel `Voiture.recevoir_bilan()`.
- [ ] **77. `__str__`** : méthode spéciale qui renvoie (`return`, pas `print`) le texte affiché par `print(objet)` ou `str(objet)` ; sans elle, `print` affiche `<__main__.Voiture object at 0x...>`.
- [ ] **78. Héritage** : `class Chat(Animal):` → la classe enfant récupère les attributs et méthodes du parent (`tarzan.boire()` alors que `boire` est définie dans `Animal`) et peut en ajouter (`parler`, `aime_herbe_chat`).
- [ ] **79. `super()`** : `super().__init__(...)` appelle le `__init__` du parent pour créer ses attributs, puis l'enfant ajoute les siens ; si l'enfant n'ajoute rien (ex. `Chien`), son `__init__` peut être supprimé.
- [ ] **80. Une classe par fichier** : `animal.py`, `chat.py`, `chien.py` + `main.py` qui les utilise ; l'enfant importe son parent (`from animal import Animal`) ; lancer `python main.py` depuis le dossier des fichiers.
- [ ] **81. Redéfinir une méthode** : l'enfant réécrit une méthode du parent sous le même nom (`boire` dans `Chat`) → c'est sa version qui est appelée ; `super().manger()` dans la nouvelle version appelle en plus celle du parent (compléter au lieu de remplacer).

## Module 42 — Python-M01 (Code Cultivation)

Notions du module, exercice par exercice (à développer plus tard). Fil rouge : une classe `Plant` qu'on enrichit à chaque exercice.

### Règles générales du module

- [ ] **82. Contraintes 42** : Python 3.10+, `flake8` sans erreur, annotations de type partout vérifiées par `mypy`, classes en `PascalCase` et fonctions/variables en `snake_case`, seules les fonctions listées dans « Authorized » (+ `class`, `def` et le bloc `if __name__`).

### ex0 — Point d'entrée d'un programme

- [ ] **83. `if __name__ == "__main__":`** : pourquoi ce bloc existe (fichier lancé directement vs importé), lien avec les imports.
- [ ] **84. Shebang** : ligne `#!/usr/bin/env python3`, rendre un script exécutable (`chmod +x`, `./script.py`).

### ex1 — Classe et objets

- [ ] **85. Classe comme modèle** : une classe `Plant` au lieu de variables séparées par plante ; instancier plusieurs objets.
- [ ] **86. Attributs d'instance / méthode `show()`** : données propres à chaque objet, méthode d'affichage.

### ex2 — Méthodes qui modifient l'état

- [ ] **87. Méthodes `grow()` / `age()`** : un objet modifie ses propres attributs ; comportements différents selon la plante (ex. `growth_rate`).
- [ ] **88. Simulation dans le temps** : boucle `range()` sur des jours, calcul d'un écart (début/fin), `round()` et format `:.1f`.

### ex3 — Constructeur

- [ ] **89. `__init__` avec paramètres** : créer et initialiser en une seule ligne ; objet utilisable dès sa création ; valeurs par défaut.

### ex4 — Encapsulation

- [ ] **90. Convention « protégé »** : attribut `_height` (un `_`) ; différence avec le *name mangling* `__height` (non demandé ici).
- [ ] **91. Getters / setters** : `get_height()`, `set_height()` ; accès contrôlé depuis l'extérieur.
- [ ] **92. Validation des données** : refuser une valeur négative, message d'erreur depuis la classe, donnée inchangée ou valeur par défaut ; setter qui renvoie `bool`.

### ex5 — Héritage

- [ ] **93. Classes spécialisées** : `Flower`, `Tree`, `Vegetable` héritent de `Plant` ; ne pas dupliquer le code commun.
- [ ] **94. `super()` dans `__init__`** : transmettre au parent ses paramètres, puis ajouter ses propres attributs.
- [ ] **95. Redéfinir une méthode en complétant** : `show()` appelle `super().show()` puis affiche ses infos ; idem `grow()` / `age()` pour `Vegetable`.

### ex6 — Garden Analytics (synthèse)

- [ ] **96. `@staticmethod`** : méthode sans `self` ni `cls` (ex. « cet âge dépasse-t-il un an ? »), appelée via la classe.
- [ ] **97. `@classmethod` comme constructeur alternatif** : `cls(...)` pour créer une plante « anonyme » ; type de retour entre guillemets (`-> "Plant"`, forward reference).
- [ ] **98. Héritage sur plusieurs niveaux** : `Seed → Flower → Plant` ; `super()` remonte étage par étage ; passer les bons paramètres au parent **direct**.
- [ ] **99. Classe imbriquée (nested class)** : une classe `_Stats` définie dans `Plant`, accès `Plant._Stats`.
- [ ] **100. Composition** : un objet en contient un autre (`self._stats = Plant._Stats()`) ; « possède un » vs « est un » (héritage).
- [ ] **101. Classe vs objet** : appeler une méthode sur l'objet fabriqué (`self._stats.add()`), pas sur la classe (`self._Stats.add(self)`).
- [ ] **102. Compter des appels** : incrémenter un compteur une fois par appel de méthode (hors de la boucle) ; encapsulation des compteurs (méthodes `add_...` + `display`).
- [ ] **103. Hériter d'une classe imbriquée** : `Tree._TreeStats(Plant._Stats)` ajoute un compteur et redéfinit `display()`.
- [ ] **104. Piège mypy : type d'attribut** : garder une 2e référence bien typée (`self._tree_stats`) vers le même objet pour accéder aux méthodes propres à la sous-classe.
- [ ] **105. Fonction libre** : fonction hors de toute classe, appelée `fonction(objet)` et non `objet.fonction()`.
- [ ] **106. Polymorphisme** : même appel (`plant.display_stats()`), comportement différent selon l'objet ; pas besoin d'`isinstance`.
- [ ] **107. Méthode publique de délégation** : `display_stats()` donne accès au privé `_stats` sans le toucher depuis l'extérieur.

## Module 42 — Python-M02 (Garden Guardian)

Gestion des erreurs (exceptions), exercice par exercice. Fil rouge : un jardin connecté dont les données de capteurs peuvent être invalides ; le programme ne doit **jamais planter**.

### ex0 — Attraper une erreur

- [ ] **108. Exception** : erreur levée par Python pendant l'exécution (ex. `int("abc")` → `ValueError: invalid literal for int() with base 10: 'abc'`) ; non attrapée, elle affiche un **Traceback** et **arrête tout le programme**.
- [ ] **109. `try` / `except`** : `try:` contient le code risqué ; si une erreur survient, Python saute directement dans `except ValueError:` (le reste du `try` est ignoré) puis le programme **continue** après le bloc.
- [ ] **110. `except ... as e`** : `e` contient l'erreur attrapée ; `print(f"Erreur : {e}")` affiche son message ; `except Exception:` attrape presque toutes les erreurs, mieux vaut viser le type précis (`ValueError`).

### ex1 — Lever une erreur soi-même

- [ ] **111. `raise`** : `raise ValueError("message")` déclenche une erreur volontairement, quand la donnée est techniquement valide mais refusée par nos règles (ex. `"100"` se convertit, mais 100 °C est trop chaud pour une plante).
- [ ] **112. `raise` coupe la fonction** : comme un `return`, il arrête la fonction immédiatement (les lignes suivantes, `return` compris, ne s'exécutent pas) ; l'erreur remonte jusqu'au `except` de l'appelant, ou fait planter le programme s'il n'y en a pas.
- [ ] **113. Valider avec des `if` + `raise`** : tester chaque cas invalide (`if n < 0: raise ...`, `if n > 40: raise ...`), puis `return n` à la fin : on n'y arrive que si tout est bon ; comparer avec `<` / `>` (bornes incluses) plutôt que `range(0, 40)` qui exclut 40.
- [ ] **114. Choisir le type d'exception** : `ValueError` = bon type mais mauvaise valeur ; en réutilisant le même type, un seul `except ValueError as e` attrape à la fois l'erreur de `int()` et les nôtres ; message clair via f-string (`f"{n}°C is too hot for plants (max 40°C)"`).

### ex2 — Les différents types d'erreurs

- [ ] **115. Types d'exceptions courants** : `ValueError` (bon type, mauvaise valeur : `int("abc")`), `ZeroDivisionError` (`5 / 0`), `FileNotFoundError` (`open("/fichier/inexistant")`), `TypeError` (types incompatibles : `"4" + 5`) ; chaque type indique **ce qui** s'est mal passé, pour pouvoir réagir différemment selon le cas.
- [ ] **116. Plusieurs `except` pour un seul `try`** : Python les teste dans l'ordre et n'exécute que le **premier** qui correspond (comme `if` / `elif`) ; chaque `except` vise un seul type, donc on sait lequel on a attrapé sans `type()` (`print(f"Caught ValueError: {e}")`).
- [ ] **117. Un `except` pour plusieurs types** : `except (ValueError, TypeError) as e:` (tuple entre parenthèses) → même traitement pour plusieurs erreurs ; mais on ne sait plus laquelle c'était.
- [ ] **118. Ordre des `except`** : `except Exception` attrape (presque) tout ; placé en premier, il intercepte toutes les erreurs et les `except` suivants ne servent plus jamais → toujours du plus précis au plus général.
- [ ] **119. Code après l'appel dans le `try`** : `try: f()` puis `print("OK")` → le `print` ne s'exécute que si `f()` n'a levé aucune erreur (sinon Python saute directement au `except`).
- [ ] **120. Expression seule sur une ligne** : `5 / 0` ou `int("abc")` sans `n =` est valide ; utile pour déclencher une erreur sans variable inutile (évite aussi que mypy se plaigne d'une variable qui change de type).
- [ ] **121. Message selon l'ordre des opérandes** : `"4" + 5` → `can only concatenate str (not "int") to str` ; `5 + "4"` → `unsupported operand type(s) for +: 'int' and 'str'` ; c'est l'opérande de gauche qui « décide » de l'opération.
- [ ] **122. mypy vs exécution** : mypy détecte `"4" + 5` **avant** de lancer le programme (analyse statique), Python seulement en exécutant la ligne ; ici l'erreur mypy est gardée exprès car le but est de provoquer le `TypeError`.
- [ ] **123. Variable de boucle** : dans `for number in operations:`, c'est `number` qui prend chaque élément, `operations` reste la liste entière ; `_` seulement si la variable ne sert pas ; nom au pluriel pour la liste, au singulier pour l'élément.

### ex3 — Créer ses propres types d'erreurs

- [ ] **124. Exception personnalisée** : une exception est une classe ; `class GardenError(Exception): pass` suffit à créer un nouveau type, utilisable avec `raise GardenError("...")` et `except GardenError as e:` ; `ValueError`, `TypeError`… sont elles-mêmes des classes qui héritent d'`Exception`.
- [ ] **125. Pourquoi en créer** : une erreur « métier » (`PlantError`) dit tout de suite d'où vient le problème, là où une `ValueError` peut venir de n'importe où ; on peut l'attraper sans risquer d'attraper par erreur une `ValueError` d'un autre code.
- [ ] **126. Message par défaut** : `def __init__(self, message: str = "Unknown plant error") -> None:` puis `super().__init__(message)` ; `raise PlantError()` → message par défaut, `raise PlantError("...")` → message donné ; sans `super().__init__(message)`, `{e}` n'affiche plus le message.
- [ ] **127. Hiérarchie d'erreurs** : `Exception → GardenError → PlantError / WaterError` ; parent défini **avant** les enfants dans le fichier.
- [ ] **128. Attraper le parent attrape les enfants** : une `PlantError` *est une* `GardenError` (héritage) → `except GardenError` attrape `PlantError` et `WaterError` ; c'est pour ça qu'`except Exception` attrape presque tout et qu'on range les `except` de l'enfant vers le parent.
- [ ] **129. Séparer lever et attraper** : la fonction qui détecte le problème fait seulement le `raise` (sans `try`) ; c'est l'appelant qui met l'appel dans un `try` et choisit quoi attraper (type précis ou parent) ; si la fonction attrape elle-même son erreur, celle-ci ne remonte jamais.
- [ ] **130. Où ranger le `raise`** : dans une fonction libre (logique du jardin), pas dans la classe d'exception (qui décrit seulement l'erreur) ; comme `int()` lève `ValueError` sans être rangée dedans.

### ex4 — Le bloc `finally` (toujours nettoyer)

- [ ] **131. `try` / `except` / `else` / `finally`** : ordre imposé ; `else` = seulement si aucune erreur ; `finally` = **toujours**, erreur ou non, attrapée ou non (si elle n'est pas attrapée, elle remonte après le `finally`).
- [ ] **132. `return` + `finally`** : un `return` dans le `try` ou l'`except` est mis en attente : le `finally` s'exécute d'abord, puis la fonction rend la main ; ne jamais mettre de `return` **dans** le `finally` (il écrase le résultat et avale les exceptions).
- [ ] **133. Nettoyer une ressource** : ouvrir **avant** le `try`, utiliser dans le `try`, fermer dans le `finally` ; mettre la fermeture simplement après le bloc ne marche pas si un `return` ou une erreur non attrapée fait sortir avant.
- [ ] **134. `try` autour de la boucle ou dedans** : `try` autour du `for` → la 1re erreur arrête toute la boucle et `finally` s'exécute une fois ; `try` dans le `for` → chaque tour est protégé, la boucle continue et `finally` s'exécute à chaque tour.
- [ ] **135. Clause de garde (guard clause)** : tester le cas invalide en premier (`if ... != ...: raise ...`), puis le code normal sans `else` ; `raise` coupe la fonction, donc le `else` est inutile.
- [ ] **136. Tester la casse avec `capitalize()`** : `capitalize()` ne vérifie rien, elle fabrique une nouvelle chaîne (1re lettre en majuscule, **tout le reste en minuscules**) ; nom valide si `nom == nom.capitalize()` ; donc `"Cherry Tomato"` est refusé.
- [ ] **137. Une donnée par appel** : une fonction qui prend **une** liste, appelée autant de fois que nécessaire, plutôt que `list1, list2` en paramètres (code dupliqué, nombre de listes figé) ; le `return` ne sort alors que de l'appel en cours, et les scénarios restent indépendants.
- [ ] **138. Liste en paramètre** : type hint `list[str]` (type des éléments entre crochets, natif depuis 3.9, sans import) ; ne pas nommer le paramètre `list` : il masque le type natif (*shadowing*), `list(...)` ne marche plus dans la fonction.
- [ ] **139. Une responsabilité par niveau** : `main` (titre, annonce des scénarios, message final, 1 fois) → `test_watering_system` (ouvre / ferme, 1 fois par liste) → `water_plant` (1 fois par plante) ; se demander « combien de fois ce message doit-il s'afficher ? ».
- [ ] **140. Fichier autonome** : redéfinir `GardenError` / `PlantError` dans l'ex4 plutôt qu'importer depuis `ex3/` : lancé depuis `ex4/`, `from ft_custom_errors import ...` donnerait une `ModuleNotFoundError` ; ne pas rendre de `__pycache__`.
