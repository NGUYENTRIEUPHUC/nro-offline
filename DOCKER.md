# NRO Offline - Docker Setup Guide

This guide explains how to run NRO Offline server using Docker on your Ubuntu server.

## Prerequisites

- Ubuntu server with Docker and Docker Compose installed
- Ports 14444 and 14445 available (or configure different ports)
- At least 2GB RAM and 5GB disk space

## Quick Start

### 1. Build and Start the Containers

```bash
docker-compose up -d
```

This will start:
- MySQL database (on port 3306)
- NRO server container (on ports 14444, 14445)

### 2. Initial Setup

The first time you run this, you need to download the server files and import the database.

Access the NRO server container:

```bash
docker-compose exec nro-server python3 nro.py
```

You'll see a menu:
```
=== MENU ===
1. Download and install server
2. Download and import SQL
3. Start server
4. Exit
```

**Follow these steps:**

1. Choose **1** - Download and install server files (wait for completion)
2. Choose **2** - Download and import SQL database
   - Enter MySQL details:
     - Host: `mysql`
     - User: `nro_user`
     - Password: `nro_password`
     - Port: `3306`
3. Choose **3** - Start the server

### 3. Restart the Container (Optional)

After setup, you can restart the container to use the automatic startup:

```bash
docker-compose restart nro-server
```

## Integration with Caddy and Cloudflare Tunnel

### Option 1: Expose via Cloudflare Tunnel (Recommended for Game Server)

Since this is a game server using TCP connections (not HTTP), you'll want to use Cloudflare Tunnel for TCP:

1. **Configure cloudflared for TCP:**

```bash
cloudflared tunnel route ip add <your-public-ip>/32 <tunnel-name>
```

2. **Update your tunnel config** to include the game server:

```yaml
# Example cloudflared config
tunnel: <tunnel-id>
credentials-file: /path/to/credentials.json

ingress:
  - hostname: nro.yourdomain.com
    service: tcp://nro-server:14445
  - service: http_status:404
```

### Option 2: Direct Port Exposure

If you want direct access without tunneling:

```bash
# In docker-compose.yml, expose ports to your host:
ports:
  - "14445:14445"
  - "14444:14444"
```

Then configure your firewall:
```bash
sudo ufw allow 14445/tcp
sudo ufw allow 14444/tcp
```

### Option 3: Reverse Proxy with Caddy (if game supports HTTP/WebSocket)

Add to your Caddyfile:
```
nro.yourdomain.com {
    reverse_proxy nro-server:14445
}
```

**Note:** Most game servers use raw TCP, not HTTP, so Caddy might not work directly.

## Docker Compose Configuration

### Custom Ports

Edit `docker-compose.yml`:

```yaml
services:
  nro-server:
    ports:
      - "YOUR_PORT:14445"
      - "YOUR_PORT2:14444"
```

### Custom MySQL Credentials

Edit `docker-compose.yml`:

```yaml
services:
  mysql:
    environment:
      MYSQL_ROOT_PASSWORD: your_secure_password
      MYSQL_USER: your_username
      MYSQL_PASSWORD: your_secure_password
```

And update the nro-server environment accordingly.

## Useful Commands

```bash
# Start containers
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs -f nro-server

# Access interactive shell
docker-compose exec nro-server bash

# Restart server
docker-compose restart nro-server

# View MySQL logs
docker-compose logs -f mysql

# Access MySQL
docker-compose exec mysql mysql -u nro_user -p

# Rebuild after changes
docker-compose up -d --build
```

## Data Persistence

Your data is stored in:
- `./NRO-Server/` - Game server files
- `./data/` - Application data
- Docker volume `mysql_data` - MySQL database

To backup your data:
```bash
# Backup game files
tar -czf nro-backup-$(date +%Y%m%d).tar.gz NRO-Server/ data/

# Backup MySQL
docker-compose exec mysql mysqldump -u nro_user -pnro_password nro > nro-db-backup-$(date +%Y%m%d).sql
```

## Networking with Existing Caddy/Cloudflare Setup

To integrate with your existing Docker network:

1. **Find your existing network:**
```bash
docker network ls
```

2. **Update docker-compose.yml:**
```yaml
networks:
  nro-network:
    external: true
    name: your_existing_network_name
```

3. **Or connect manually:**
```bash
docker network connect your_caddy_network nro-server
```

## Troubleshooting

### Server won't start
```bash
# Check logs
docker-compose logs -f nro-server

# Verify MySQL is running
docker-compose ps
```

### Can't connect to game
- Verify ports are exposed: `docker-compose ps`
- Check firewall: `sudo ufw status`
- Verify server is running inside container: `docker-compose exec nro-server ps aux`

### Database connection issues
```bash
# Test MySQL connection from nro-server
docker-compose exec nro-server mysql -h mysql -u nro_user -pnro_password
```

### Reset everything
```bash
docker-compose down -v
rm -rf NRO-Server/ data/
docker-compose up -d
# Then run setup again
```

## Security Considerations

1. **Change default MySQL passwords** in production
2. **Use firewall rules** to restrict access
3. **Keep Docker images updated:**
   ```bash
   docker-compose pull
   docker-compose up -d --build
   ```
4. **Backup regularly** (see Data Persistence section)

## Client Configuration

Players need to:
1. Download the NRO APK (see main README.md)
2. Configure server address to point to: `your-server-ip:14445` or `nro.yourdomain.com:14445`

## Support

For issues with:
- Original project: See main README.md
- Docker setup: Check logs and troubleshooting section above
