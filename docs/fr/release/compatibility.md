# Compatibilité

<!-- checkpoint-2026-10-30:start -->
## 2026-10-30

Le 30 octobre 2026, le candidat installé a réussi les contrôles sans action physique sur Home Assistant 2026.10.4 après le redémarrage effectué par l’utilisateur. Les 119 fichiers et les empreintes inchangées des certificats et clés ont été vérifiés par SSH. Les validations du cycle de vie, de HACS et du retour arrière, de la sécurité, du matériel et de l’interface restent à réaliser ; ces résultats ne certifient pas une copie locale différente.

[2026-10-30](../../validation/OCTOBER_2026_VALIDATION_STATUS.md).
<!-- checkpoint-2026-10-30:end -->

BTDoor Security+ cible **Home Assistant Core de la 2026.1.0 à la version stable actuelle**. La ligne actuelle, désormais 2026.12.x, est l’environnement principal de validation finale ; la version minimale n’est acceptée qu’après réussite des contrôles. Un simple import ne prouve pas la compatibilité runtime.

Compilation, tests automatiques, runtime Home Assistant, passerelle physique, Alexa et Google Assistant sont des preuves distinctes. Installation propre, mise à niveau, configuration, rechargement, déchargement, redémarrage, identité du registre et isolation multi-entrée sont obligatoires avant Stable.

Alexa possède une validation réelle. Google Assistant est pris en charge par l’exposition des entités Home Assistant mais demeure non vérifié.
