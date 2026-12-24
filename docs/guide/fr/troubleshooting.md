# Dépannage

## Messages pendant la configuration

| Message | Que faire |
|---|---|
| Impossible de se connecter à MyHomeWeb. | Vérifiez que Home Assistant accède à Internet, puis réessayez. |
| Adresse e-mail ou mot de passe MyHomeWeb incorrect. Vérifiez les identifiants utilisés dans l’application BTicino Door Entry. | Connectez-vous à l’application officielle Door Entry avec la même adresse e-mail et le même mot de passe, puis saisissez-les à nouveau. |
| Le cloud BTicino a renvoyé une réponse inattendue. | Attendez quelques minutes et réessayez. Si le problème persiste, consultez le journal. |
| Aucune passerelle Door Entry compatible n’a été trouvée. | Vérifiez dans l’application Door Entry que ce compte voit la passerelle. |
| Impossible de se connecter au serveur SIP BTicino. | Vérifiez la connexion Internet. Si vous avez activé la vérification du certificat du serveur SIP, désactivez-la dans le formulaire et réessayez. |
| Les identifiants ou le certificat SIP provisionnés ont été refusés. | Recommencez la configuration depuis la première étape. |
| Impossible de provisionner ou valider l’appareil SIP BTicino. | Recommencez la configuration. Si le problème persiste, consultez le journal. Vérifiez que le compte voit la passerelle configurée. Si la vérification du certificat du serveur SIP est active, désactivez-la depuis *Reconfigurer*. |
| Erreur inattendue. Consultez le journal Home Assistant. | Ouvrez **Paramètres → Système → Journaux** et cherchez `btdoor_security_plus`. |
| Cette passerelle est déjà configurée. | Rien à faire : utilisez l’entrée existante ou choisissez une autre passerelle. |
| Le compte sélectionné ne contient pas la passerelle configurée. | Connectez-vous avec le compte qui possède la passerelle configurée. |

## Avis dans Home Assistant

| Message | Que faire |
|---|---|
| Certificat BTicino manquant | Ouvrez *Reconfigurer* et terminez la configuration : le certificat est demandé à nouveau. |
| Redémarrage requis pour les phrases BTDoor Assist | Redémarrez Home Assistant une fois : les nouvelles phrases sont chargées au démarrage. |

## Le portail ne s’ouvre pas

1. Vérifiez que la connexion SIP est enregistrée.
2. Regardez le portail avant de répéter la commande. Si la connexion a été coupée après l’envoi, il s’est peut-être déjà ouvert : l’intégration ne renvoie pas la commande d’elle-même.
3. Avec plusieurs passerelles, choisissez celle à ouvrir.

## Signaler un problème

Ouvrez **Paramètres → Appareils et services → BTDoor Security+** et choisissez **Télécharger les diagnostics**. Les données sensibles sont retirées, mais lisez le fichier avant de le partager. Ne publiez jamais de mots de passe, de certificats ou de clés.

## Supprimer l’intégration

1. Ouvrez **Paramètres → Appareils et services → BTDoor Security+**, puis choisissez **Supprimer** dans le menu de l’entrée (nommée **Bticino DS+ Suite**). Home Assistant supprime alors définitivement l’état enregistré, les événements, l’**historique des appels**, les fichiers exportés, les journaux et les rapports d’assistance de cette intégration. Avec la dernière entrée, il supprime aussi les phrases vocales, sauf celles que vous avez modifiées. Pour conserver l’historique des appels, copiez-le d’abord ailleurs.
2. Retirez BTDoor Security+ de HACS ou supprimez `custom_components/btdoor_security_plus`. **Les certificats enregistrés dans ce dossier sont aussi supprimés.**
3. Jusqu’à la version 1.1.0-rc.17, ces fichiers restent dans le dossier de configuration. Supprimez-les à la main si vous n’en avez plus besoin :
   - `custom_sentences/<langue>/btdoor_security_plus.yaml` et `.sha256` : les phrases vocales.
   - `.storage/btdoor_security_plus.*` : état enregistré, événements et **historique des appels**.
   - `btdoor_security_plus/` : fichiers exportés, s’il existe.
4. Redémarrez Home Assistant.

La suppression ne contacte pas BTicino : Home Assistant n’efface pas le nom d’appareil enregistré dans son cloud.
