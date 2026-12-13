# Comment développer cette intégration

## Pré-requis
- Docker Desktop (démarré)
- Visual Studio Code (optionnel, pour le debug)

## Préparer l'environnement
1. Fork le repository [`somfy-protexial`](https://github.com/the8tre/somfy-protexial)
2. Clone le repository en local

## Lancer Home Assistant
```bash
scripts/develop          # équivalent à : docker compose up
```
Ou depuis VS Code : **Tasks: Run Task** → **Run Home Assistant on port 8123**.

- Utilise l'image officielle `ghcr.io/home-assistant/home-assistant` (version par défaut dans `docker-compose.yml`, modifiable : `HA_VERSION=2026.12.2 scripts/develop`).
- `config/` est monté comme configuration HA et `custom_components/somfy_protexial` directement dans le container : après une modification du code, `docker compose restart` suffit.
- Ouvrir http://localhost:8123, créer le compte, puis ajouter **Somfy Protexial** dans Paramètres → Appareils et services.
- Logs : `docker compose logs -f`.
- Arrêt : Ctrl-C ou `docker compose down` (la déconnexion de la centrale est effectuée à l'arrêt de HA).

> [!WARNING]
> Une instance locale branchée sur votre vraie centrale l'interroge en plus de votre Home Assistant habituel (consommation des piles, sessions concurrentes). Arrêtez l'une des deux instances pendant vos essais.

## Debugger l'intégration
1. Home Assistant doit être en train de tourner (`scripts/develop`)
2. Dans VS Code, exécuter le profil de lancement **debugpy: Attach Docker** (port 5678)
