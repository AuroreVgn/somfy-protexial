# Developing this integration

[Version française](./DEVELOPMENT.fr.md)

## Prerequisites
- Docker Desktop (running)
- Visual Studio Code (optional, for debugging)

## Prepare the environment
1. Fork the [`somfy-protexial` repository](https://github.com/the8tre/somfy-protexial).
2. Clone your fork locally.

## Start Home Assistant

```bash
scripts/develop          # equivalent to: docker compose up
```

Or from VS Code: **Tasks: Run Task** → **Run Home Assistant on port 8123**.

### Choose the Home Assistant version

The default version is defined in `docker-compose.yml` (currently `2026.12.2`). You can override it with the `HA_VERSION` environment variable:

```bash
# Default stable version defined in docker-compose.yml
scripts/develop

# Latest Home Assistant development build (Core dev branch)
HA_VERSION=dev scripts/develop

# Latest beta build
HA_VERSION=beta scripts/develop

# A specific stable version
HA_VERSION=2026.12.2 scripts/develop
```

The `dev` and `beta` tags are moving targets: the image they refer to can change over time. The `dev` image follows Home Assistant Core development and may contain breaking changes or regressions. Use a specific version when you need reproducible tests.

### Environment details
- Uses the official `ghcr.io/home-assistant/home-assistant` image.
- `config/` is mounted as the Home Assistant configuration directory, and `custom_components/somfy_protexial` is mounted directly into the container. After changing integration code, `docker compose restart` is sufficient.
- Open http://localhost:8123, create the account, then add **Somfy Protexial** from Settings → Devices & services.
- Logs: `docker compose logs -f`.
- Stop with Ctrl-C or `docker compose down`.

> [!WARNING]
> If the local instance is connected to your real alarm, it will poll the alarm in addition to your usual Home Assistant instance. This can increase battery usage and cause concurrent sessions. Stop one instance while testing.

## Debug the integration

1. Make sure Home Assistant is running with `scripts/develop`.
2. In VS Code, select **Run and Debug** and start the **debugpy: Attach Docker** configuration (port 5678).

> [!NOTE]
> The debugpy server is enabled in the supplied Home Assistant configuration and the VS Code attach profile is provided. However, the actual connection from VS Code has not yet been tested. Successful debugger attachment therefore remains to be verified.

You can set breakpoints in the integration files under `custom_components/somfy_protexial`.

