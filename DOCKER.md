# NRO Offline - Docker Setup Guide

This guide explains how to run NRO Offline server using Docker, integrated with your existing selfhosted infrastructure.

## Prerequisites

- Linux system (Ubuntu, Zorin OS, etc.) with Docker and Docker Compose installed
- Existing Docker network named `selfnet` (or modify the network name in docker-compose.yml)
- At least 1.5GB RAM and 5GB disk space available
- User and group IDs configured (typically PUID=1000, PGID=1000)

## Integration with Existing Setup

This configuration is designed to work alongside your existing services (Caddy, Cloudflare Tunnel, etc.) on the same Docker network.

### 1. Add Environment Variables

Add these variables to your existing `.env` file in your selfhost directory:

```bash
# NRO MySQL Configuration
NRO_MYSQL_ROOT_PASSWORD=your_secure_root_password
NRO_MYSQL_PASSWORD=your_secure_nro_password
```

Or copy the example file:
```bash
cat .env.example >> ~/Desktop/selthost/.env
# Then edit to set secure passwords
```

### 2. Copy NRO Directory to Your Selfhost Location

```bash
# Option 1: Clone directly to your selfhost directory
cd ~/Desktop/selthost
git clone https://github.com/NGUYENTRIEUPHUC/nro-offline nro

# Option 2: Copy from current location
cp -r /path/to/nro-offline ~/Desktop/selthost/nro
```

### 3. Build and Start the Containers

```bash
cd ~/Desktop/selthost/nro
docker-compose up -d
```

This will start:
- MySQL database container (nro-mysql) on the selfnet network
- NRO server container (nro-server) on the selfnet network

### 4. Initial Server Setup

The first time you run this, you need to download the server files and import the database.

Access the NRO server container:

```bash
cd ~/Desktop/selthost/nro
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
     - Host: `nro-mysql`
     - User: `nro_user`
     - Password: `<the password you set in NRO_MYSQL_PASSWORD>`
     - Port: `3306`
3. Choose **3** - Start the server

### 5. Restart the Container (Optional)

After setup, you can restart the container to use the automatic startup:

```bash
docker-compose restart nro-server
```

## Integration with Your Existing Caddy and Cloudflare Tunnel

Since NRO is a game server using **TCP connections** (not HTTP), there are a few ways to expose it:

### Option 1: Direct Port Exposure (Simplest)

Expose the game server ports directly to your host machine. Add to the `nro-server` service in docker-compose.yml:

```yaml
  nro-server:
    # ... existing config ...
    ports:
      - "14445:14445"  # Main game port
      - "14444:14444"  # Alternative port
```

Then configure your firewall on Zorin OS:
```bash
sudo ufw allow 14445/tcp comment 'NRO Game Server'
sudo ufw allow 14444/tcp comment 'NRO Game Server Alt'
```

**Advantages:** Simple, low latency for gaming
**Disadvantages:** Direct internet exposure, need to manage firewall rules

### Option 2: Cloudflare Tunnel with Spectrum (Requires Cloudflare Pro Plan)

Cloudflare Spectrum allows TCP/UDP proxying for game servers. If you have a Pro plan or higher:

1. In Cloudflare Dashboard → Traffic → Spectrum
2. Create new application:
   - Type: TCP
   - Origin Port: 14445
   - Edge Port: 14445 (or your choice)
   - Origin: `nro-server:14445`

Then update your cloudflared configuration to route to the container on the selfnet network.

**Advantages:** DDoS protection, doesn't expose your IP
**Disadvantages:** Requires paid Cloudflare plan, may add latency

### Option 3: Cloudflare Tunnel with Access (Free, but more complex)

Use `cloudflared access` for TCP over HTTPS:

```yaml
# Add to your cloudflared config
ingress:
  - hostname: nro.yourdomain.com
    service: tcp://nro-server:14445
  - service: http_status:404
```

Then players connect using `cloudflared access tcp` client.

**Advantages:** Free, secure
**Disadvantages:** Players need cloudflared client installed

### Option 4: Hybrid - Admin via Tunnel, Players Direct

- Admin/management interface via Cloudflare Tunnel (if NRO has one)
- Game traffic via direct port exposure for better performance

### Recommended Setup for Your Infrastructure

Since you already have Caddy and Cloudflare Tunnel running, I recommend:

1. **For game traffic:** Use direct port exposure (Option 1) for best performance
2. **For admin panel** (if exists): Proxy through Caddy and Cloudflare Tunnel

Example Caddyfile addition (if NRO has HTTP admin panel):
```
nro-admin.yourdomain.com {
    reverse_proxy nro-server:8080
}
```

**Note:** Caddy cannot proxy raw TCP game traffic (ports 14444/14445). Those must be exposed directly or via Cloudflare Spectrum.

## Docker Compose Configuration

### Custom MySQL Credentials

Change passwords in your `.env` file:

```bash
NRO_MYSQL_ROOT_PASSWORD=your_new_secure_password
NRO_MYSQL_PASSWORD=your_new_secure_password
```

Then restart the containers:
```bash
docker-compose down
docker-compose up -d
```

### Custom Resource Limits

Edit `docker-compose.yml` deploy section if you need different limits:

```yaml
deploy:
  resources:
    limits:
      cpus: '1.5'      # Increase CPU allocation
      memory: 2048M    # Increase memory allocation
```

## Useful Commands

All commands should be run from `~/Desktop/selthost/nro/` directory:

```bash
# Start containers
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs -f nro-server
docker-compose logs -f nro-mysql

# Access interactive shell in NRO server
docker-compose exec nro-server bash

# Run the NRO menu
docker-compose exec nro-server python3 nro.py

# Restart server
docker-compose restart nro-server

# Access MySQL
docker-compose exec nro-mysql mysql -u nro_user -p

# Rebuild after changes
docker-compose up -d --build

# View all your running containers (including existing ones)
docker ps

# Check network connectivity
docker network inspect selfnet
```

## Managing Alongside Your Other Services

Since NRO runs on the same `selfnet` network as your other services:

```bash
# View all services on the network
docker network inspect selfnet | grep Name

# Check resource usage of all containers
docker stats

# Update all containers (with Watchtower)
# NRO will be updated automatically if you push to a registry
```

## Data Persistence

Your data is stored in:
- `~/Desktop/selthost/nro/data/nro-server/NRO-Server/` - Game server files
- `~/Desktop/selthost/nro/data/nro-server/data/` - Application data
- `~/Desktop/selthost/nro/data/nro-mysql/` - MySQL database files

To backup your data:
```bash
cd ~/Desktop/selthost/nro

# Backup everything
tar -czf ~/nro-backup-$(date +%Y%m%d).tar.gz data/

# Backup just MySQL database
docker-compose exec nro-mysql mysqldump -u nro_user -p${NRO_MYSQL_PASSWORD} nro > ~/nro-db-backup-$(date +%Y%m%d).sql

# Restore database backup
docker-compose exec -T nro-mysql mysql -u nro_user -p${NRO_MYSQL_PASSWORD} nro < ~/nro-db-backup-YYYYMMDD.sql
```

Add to your backup routine:
```bash
# In your existing backup script
tar -czf /backups/nro-$(date +%Y%m%d).tar.gz ~/Desktop/selthost/nro/data/
```

## Troubleshooting

### Container won't start - network not found

If you get an error about `selfnet` network not existing:

```bash
# Create the network manually
docker network create selfnet

# Or use a different network name in docker-compose.yml
```

### Server won't start
```bash
# Check logs
docker-compose logs -f nro-server

# Verify MySQL is running
docker-compose ps

# Check if MySQL is healthy
docker inspect nro-mysql | grep Health -A 10
```

### Permission denied errors

Make sure your user owns the data directories:
```bash
sudo chown -R 1000:1000 ~/Desktop/selthost/nro/data/
```

Or use your actual UID/GID:
```bash
sudo chown -R $(id -u):$(id -g) ~/Desktop/selthost/nro/data/
```

### Can't connect to game
- Verify ports are exposed (if you added them): `docker-compose ps`
- Check firewall: `sudo ufw status`
- Verify server is running inside container: `docker-compose exec nro-server ps aux | grep java`
- Check if port is listening: `docker-compose exec nro-server netstat -tlnp`

### Database connection issues
```bash
# Test MySQL connection from nro-server
docker-compose exec nro-server mysql -h nro-mysql -u nro_user -p${NRO_MYSQL_PASSWORD}

# Check if MySQL container is on same network
docker network inspect selfnet | grep -A 5 nro-mysql
docker network inspect selfnet | grep -A 5 nro-server
```

### Container keeps restarting

Check if there's a startup error:
```bash
docker-compose logs --tail=50 nro-server
docker-compose logs --tail=50 nro-mysql
```

### Reset everything
```bash
cd ~/Desktop/selthost/nro
docker-compose down
rm -rf data/
docker-compose up -d
# Then run setup again (python3 nro.py)
```

### Check resource usage

If performance is poor:
```bash
# Monitor real-time resource usage
docker stats nro-server nro-mysql

# Check if hitting resource limits
docker inspect nro-server | grep -A 20 Resources
```

## Security Considerations

1. **Strong MySQL passwords** - Use secure passwords in your `.env` file:
   ```bash
   # Generate secure passwords
   openssl rand -base64 32
   ```

2. **Firewall configuration** - If exposing ports directly:
   ```bash
   sudo ufw allow 14445/tcp comment 'NRO Game Server'
   sudo ufw status
   ```

3. **Network isolation** - NRO runs on `selfnet` network, isolated from host by default

4. **Keep containers updated** - Your Watchtower service will help with this

5. **Regular backups** - Add NRO to your existing backup routine (see Data Persistence section)

6. **File permissions** - Ensure data directories are owned by correct user (1000:1000)

7. **Monitor logs** - Check for suspicious activity:
   ```bash
   docker-compose logs nro-server | grep -i "error\|fail\|attack"
   ```

## Monitoring with Portainer

You already have Portainer running! Access it to manage NRO:

1. Open Portainer in your browser
2. Navigate to Containers
3. You'll see `nro-server` and `nro-mysql` listed
4. Click for stats, logs, and management options

## Resource Management

With your existing resource limits:
- **nro-mysql**: 0.5 CPU, 512MB RAM
- **nro-server**: 1.0 CPU, 1024MB RAM

Monitor usage:
```bash
docker stats nro-server nro-mysql
```

Adjust in docker-compose.yml if needed.

## Integration Summary

Your NRO server now runs alongside:
- ✅ **Paperless** - Document management
- ✅ **Vaultwarden** - Password manager
- ✅ **Caddy** - Reverse proxy (for HTTP services)
- ✅ **Cloudflared** - Cloudflare tunnel
- ✅ **Watchtower** - Auto-updates
- ✅ **Portainer** - Container management

All on the same `selfnet` network!

## Client Configuration

Players need to:
1. Download the NRO APK (see main README.md)
2. Configure server address in the game to:
   - Direct connection: `your-server-ip:14445`
   - Or via domain (if using Cloudflare Spectrum): `nro.yourdomain.com:14445`

## Quick Reference Card

```bash
# Location
cd ~/Desktop/selthost/nro

# Start/Stop
docker-compose up -d          # Start
docker-compose down           # Stop
docker-compose restart        # Restart

# Logs
docker-compose logs -f nro-server

# Interactive
docker-compose exec nro-server python3 nro.py

# Backup
tar -czf ~/nro-backup.tar.gz data/

# Update
docker-compose pull
docker-compose up -d --build
```

## Next Steps

1. ✅ Add environment variables to `.env`
2. ✅ Copy NRO directory to `~/Desktop/selthost/nro`
3. ✅ Run `docker-compose up -d`
4. ✅ Execute initial setup via `python3 nro.py`
5. ✅ Expose ports or configure Cloudflare Tunnel
6. ✅ Configure game client
7. ✅ Monitor via Portainer and logs

## Support

For issues with:
- **Original NRO project**: See main [README.md](README.md)
- **Docker setup**: Check logs and [Troubleshooting](#troubleshooting) section
- **Network issues**: Verify `selfnet` network exists: `docker network ls`
- **Permission issues**: Check file ownership and PUID/PGID settings
