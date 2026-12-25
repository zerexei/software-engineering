## Guidelines

- Isolate databases and caches on `internal: true` bridge networks to block external internet access.
- Route inbound HTTP/HTTPS traffic through Traefik v3 over a dedicated `proxy_net` bridge network.
- Use container service names (`db`, `redis`) for inter-service communication.
- Terminate TLS automatically via Let's Encrypt ACME in production.
- Never place edge proxies and databases on a single default network or expose database ports (`5432:5432`) publicly in production.

## Patterns

### Network Isolation

Use to separate public-facing services from internal data stores.

```yaml
services:
  app:
    image: my-app:latest
    networks:
      - frontend_net
      - backend_net

  db:
    image: postgres:18-alpine
    networks:
      - backend_net

  redis:
    image: redis:8.12-alpine
    networks:
      - backend_net

networks:
  frontend_net:
  backend_net:
    internal: true
```

### Traefik v3 Reverse Proxy & TLS

Use for production ingress routing with automated Let's Encrypt certificates.

```yaml
services:
  traefik:
    image: traefik:v3.0
    command:
      - "--providers.docker=true"
      - "--providers.docker.exposedbydefault=false"
      - "--entrypoints.web.address=:80"
      - "--entrypoints.websecure.address=:443"
      - "--certificatesresolvers.myresolver.acme.tlschallenge=true"
      - "--certificatesresolvers.myresolver.acme.email=admin@yourdomain.com"
      - "--certificatesresolvers.myresolver.acme.storage=/letsencrypt/acme.json"
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock:ro
      - traefik_letsencrypt:/letsencrypt
    networks:
      - proxy_net

  api:
    image: my-app:latest
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.api.rule=Host(`api.yourdomain.com`)"
      - "traefik.http.routers.api.entrypoints=websecure"
      - "traefik.http.routers.api.tls.certresolver=myresolver"
      - "traefik.http.services.api.loadbalancer.server.port=8000"
    networks:
      - proxy_net
      - backend_net

networks:
  proxy_net:
  backend_net:
    internal: true

volumes:
  traefik_letsencrypt:
```

## Verification

- Verify internal networks block outbound access and databases have no host port bindings.
- Ensure Traefik routes requests over HTTPS with a valid TLS certificate (`curl -I https://api.yourdomain.com`).
- Run `docker network inspect <network>` to confirm `Internal: true` on backend networks.
- Report failed or skipped checks.
