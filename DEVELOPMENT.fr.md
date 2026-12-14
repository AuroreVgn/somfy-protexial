# Développer cette intégration

[English version](./DEVELOPMENT.md)

## Prérequis
- Docker Desktop (démarré)
- Visual Studio Code (facultatif, pour le débogage)

## Préparer l'environnement
1. Forkez le dépôt [`somfy-protexial`](https://github.com/the8tre/somfy-protexial).
2. Clonez votre fork en local.

## Lancer Home Assistant

```bash
scripts/develop          # équivalent à : docker compose up
```

Ou depuis VS Code : **Tasks: Run Task** → **Run Home Assistant on port 8123**.

### Choisir la version de Home Assistant

La version utilisée par défaut est définie dans `docker-compose.yml` (actuellement `2026.12.2`). Vous pouvez la remplacer avec la variable d'environnement `HA_VERSION` :

```bash
# Version stable par défaut définie dans docker-compose.yml
scripts/develop

# Dernière image de développement de Home Assistant (branche Core dev)
HA_VERSION=dev scripts/develop

# Dernière version bêta
HA_VERSION=beta scripts/develop

# Une version stable précise
HA_VERSION=2026.12.2 scripts/develop
```

Les tags `dev` et `beta` sont évolutifs : l'image correspondante peut changer au fil du temps. L'image `dev` suit le développement de Home Assistant Core et peut contenir des régressions ou des changements incompatibles. Pour des tests reproductibles, utilisez une version précise.

### Détails de l'environnement
- Utilise l'image officielle `ghcr.io/home-assistant/home-assistant`.
- Le dossier `config/` est monté comme répertoire de configuration de Home Assistant et `custom_components/somfy_protexial` est directement monté dans le conteneur. Après une modification du code de l'intégration, `docker compose restart` suffit.
- Ouvrez http://localhost:8123, créez le compte, puis ajoutez **Somfy Protexial** depuis Paramètres → Appareils et services.
- Journaux : `docker compose logs -f`.
- Arrêt : Ctrl-C ou `docker compose down`.

> [!WARNING]
> Si l'instance locale est connectée à votre véritable centrale, elle l'interrogera en plus de votre instance Home Assistant habituelle. Cela peut augmenter la consommation des piles et provoquer des sessions concurrentes. Arrêtez l'une des deux instances pendant les tests.

## Déboguer l'intégration

1. Vérifiez que Home Assistant est démarré avec `scripts/develop`.
2. Dans VS Code, ouvrez **Run and Debug** et lancez la configuration **debugpy: Attach Docker** (port 5678).

> [!NOTE]
> Le serveur debugpy est activé dans la configuration Home Assistant fournie et le profil de connexion VS Code est présent. En revanche, la connexion effective depuis VS Code n'a pas encore été testée. Le bon fonctionnement de l'attachement du debugger reste donc à valider.

Vous pouvez placer des points d'arrêt dans les fichiers de l'intégration, sous `custom_components/somfy_protexial`.

