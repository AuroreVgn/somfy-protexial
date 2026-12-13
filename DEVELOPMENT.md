# Comment développer cette intégration

## Pré-requis:
- Visual Studio Code
- Docker desktop

## Préparer l'environnement
1. Fork le repository [`somfy-protexial`](https://github.com/the8tre/somfy-protexial)
2. Clone le repository en local
3. Ouvrir le repository avec VSCode
  - Quand le repository est ouvert dans VSCode il propose **Reopen in container**. Cela lance la construction du container.
  - Si cette notification ne s'affiche pas ouvrir la palette de commande et lancer **Dev Containers: Reopen in Container**

Si VSCode n'arrive pas à résoudre les dépendances dans les imports des fichiers Python, ouvrir la paleztte de commande et lancer **Python Debugger: Clear Cache and Reload Window**

## Lancer Home Assistant
1. Ouvrir la palette de commandes et chercher **Tasks: Run Task**
2. Lancer la task **Run Home Assistant on port 8123**

## Lancer Home Assistant avec Docker (sans devcontainer)
Pré-requis : Docker Desktop démarré.

```bash
scripts/develop          # équivalent à : docker compose up
```

- Utilise l'image officielle `ghcr.io/home-assistant/home-assistant` (version par défaut dans `docker-compose.yml`, modifiable : `HA_VERSION=2026.12.2 scripts/develop`).
- `config/` est monté comme configuration HA et `custom_components/somfy_protexial` directement dans le container : après une modification du code, `docker compose restart` suffit.
- Ouvrir http://localhost:8123, créer le compte, puis ajouter **Somfy Protexial** dans Paramètres → Appareils et services.
- Arrêt : Ctrl-C ou `docker compose down` (la déconnexion de la centrale est effectuée à l'arrêt de HA).
- Debug : lancer le profil **debugpy: Attach Docker** (port 5678).

> [!WARNING]
> Une instance locale branchée sur votre vraie centrale l'interroge en plus de votre Home Assistant habituel (consommation des piles, sessions concurrentes). Arrêtez l'une des deux instances pendant vos essais.

## Debugger l'intégration
1. Home Assistant doit être en train de tourner
2. Exécuter le profile de lancement **debugpy: Attach Local**
