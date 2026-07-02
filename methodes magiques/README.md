Devoir sur les mehodes magiques et les concepts managers

   PARTIE 1: Methodes Magiques ou Dunder Methods
1. Definition et unite

-En python  une methodes magiques: est une methode predefinies dont le nom commence et se termine par un underscore(_).
-Les methodes magiques servent a masquer la complexiter et rendre le code plus lisible

2. b. la methode magique est (_call_) car losqu'elle est definit les obet se comporte comme des fonctions et peuvent recevoir des arguments

   PARTIE 2: Context Managers
1. Concept et problemtique

-En python un context managers:est un mécanisme qui garantit un nettoyage automatique dans le cas où le code quitte le bloc de travail de façon impromptue.
-Les context managers aident principalement a resoudre le probleme de l'allocation et de la libration des ressources.

2. Implementation:
a. les methodes necessaires sont
- (_enter_(self)):Ellle s'execute automatiquement au moment ou le programme entre dans le bloc with.

- (_exit_(self, exc_type, exc_val, exc_tb)):elle s'execute automatiquement lorsque le programme sort du bloc with.

3. Utilisation avec with: