# Bien démarrer

## Installation
Installez BTDoor Security+ via HACS comme dépôt personnalisé ou copiez `custom_components/btdoor_security_plus` dans la configuration Home Assistant. Redémarrez, puis ouvrez **Paramètres → Appareils et services → Ajouter une intégration**.

## Configuration
Utilisez le compte MyHomeWeb autorisé par le propriétaire et employé par l’application Door Entry officielle. Sélectionnez la bonne passerelle et terminez le provisionnement SIP. Ne copiez jamais identités, certificats ou identifiants d’une autre installation.

### Champs de configuration

| Champ | Valeur à saisir |
|---|---|
| **E-mail MyHomeWeb** | L’adresse e-mail utilisée pour vous connecter à l’application Door Entry officielle. |
| **Mot de passe MyHomeWeb** | Le mot de passe du même compte. Home Assistant le conserve pour renouveler le certificat SIP. |
| **Nom d’appareil enregistré (DeviceName)** | Le nom sous lequel Home Assistant est enregistré dans le cloud BTicino. Conservez `HomeAssistant-BTicino-DoorEntry` ou choisissez un nom reconnaissable. |
| **Serveur SIP** | Le serveur SIP de BTicino. Conservez `sipserver.bs.iotleg.com`, sauf si BTicino le modifie. |
| **Vérifier le certificat du serveur SIP** | Désactivée par défaut. Si elle est activée, Home Assistant contrôle que le serveur appartient bien à BTicino, avec la chaîne de certificats reçue lors de la configuration. Si la connexion échoue après l’activation, désactivez de nouveau l’option depuis *Reconfigurer*. |
| **Passerelle** | Affichée uniquement si le compte possède plusieurs passerelles. Choisissez celle de l’installation à connecter. |

Vous pouvez modifier ces valeurs plus tard avec *Reconfigurer* ; la passerelle reste la même. Si BTicino refuse les identifiants enregistrés, Home Assistant redemande l’adresse e-mail et le mot de passe.

## Options
Ouvrez **Paramètres → Appareils et services → BTDoor Security+** et sélectionnez l’icône de configuration. Masquer un module retire son appareil et ses entités ; les appels et l’ouverture du portail continuent de fonctionner.

| Option | Par défaut | Effet |
|---|---|---|
| **Afficher l’état du cloud** | Activée | Connexion au cloud, synchronisation de la passerelle et authentification. |
| **Afficher le moniteur SIP** | Activée | Enregistrement SIP, état de la ligne et communications. |
| **Afficher le gestionnaire d’appels** | Activée | État, historique et statistiques des appels, dernier appel. |
| **Afficher le moniteur multimédia** | Activée | État de la session média, codecs et informations RTP/SRTP. |
| **Activer la commande vocale rapide du portail** | Désactivée | Crée un interrupteur pour Alexa et Google Assistant qui ouvre le portail **sans code**. Toute personne pouvant commander un appareil autorisé peut l’ouvrir : l’activation demande donc une confirmation. |
| **Activer le mode développeur** | Désactivée | Ajoute des outils de dépannage : moniteur d’événements, inspecteur du runtime, autotests et rapports de support. |
| **Afficher le diagnostic avancé** | Désactivée | Affiche l’appareil Diagnostic avancé. Nécessite le mode développeur. |
| **Mode de débogage du support** | *Désactivé* | *Assistance* et *Débogage approfondi* enregistrent plus de détails. Utilisez-les uniquement pendant la reproduction d’un problème, puis téléchargez les diagnostics de l’intégration. |

## Première vérification
Vérifiez que la passerelle et les appareils logiques n’apparaissent qu’une fois. Contrôlez Cloud et SIP, puis utilisez `button.apri_cancello` uniquement lorsqu’il est sûr d’actionner le portail. Configuration, rechargement et redémarrage ne doivent jamais l’ouvrir automatiquement. Les Support Bundles restent privés.
