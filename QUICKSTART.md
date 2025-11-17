# NRO Offline Server - Quick Start Guide

This guide will get you up and running in under 10 minutes.

## 🚀 Automated Deployment (Recommended)

### Step 1: Run Tests

```bash
cd nro-offline
./test-setup.sh
```

This checks if your system is ready for deployment.

### Step 2: Deploy Automatically

```bash
./deploy.sh
```

This will:
- ✅ Create necessary directories
- ✅ Generate secure MySQL passwords
- ✅ Build Docker images
- ✅ Start containers
- ✅ Configure networking

### Step 3: Initial Server Setup

Once deployed, run the setup menu:

```bash
cd ~/Desktop/selthost/nro
docker-compose exec nro-server python3 nro_deobfuscated.py
```

**Follow the menu:**

1. **Choose option 1** → Downloads server files (~5 minutes)
2. **Choose option 2** → Downloads and imports database
   - When prompted for MySQL credentials:
     - Host: `nro-mysql`
     - User: `nro_user`
     - Password: (check your .env file or deployment script output)
     - Port: `3306`
3. **Choose option 3** → Starts the game server

### Step 4: Connect and Play

**Find your local IP:**
```bash
hostname -I | awk '{print $1}'
```

**Connect from game client:**
- Server address: `YOUR_LOCAL_IP:14445`
- Example: `192.168.1.100:14445`

---

## 📋 Manual Deployment

If you prefer manual setup:

### 1. Prepare Environment

```bash
# Create directory
cd ~/Desktop/selthost
git clone https://github.com/Thien-dtu/nro-offline.git nro
cd nro

# Add to .env file
nano ~/Desktop/selthost/.env
```

Add these lines:
```env
# NRO Configuration
NRO_MYSQL_ROOT_PASSWORD=your_secure_password_here
NRO_MYSQL_PASSWORD=your_secure_password_here
```

Generate secure passwords:
```bash
openssl rand -base64 32  # Run twice, use for each password
```

### 2. Create Network (if needed)

```bash
docker network create selfnet
```

### 3. Build and Start

```bash
docker-compose build
docker-compose up -d
```

### 4. Verify

```bash
docker-compose ps
docker-compose logs -f nro-mysql
```

Wait until you see: `ready for connections`

### 5. Setup Server (same as automated Step 3 above)

---

## 🔍 Verification Checklist

After deployment, verify everything is working:

- [ ] Containers are running: `docker-compose ps`
- [ ] MySQL is healthy: `docker inspect nro-mysql | grep Health`
- [ ] No errors in logs: `docker-compose logs --tail=50`
- [ ] Ports are exposed: `docker-compose ps` (should show `0.0.0.0:14445`)
- [ ] Network connectivity: `docker network inspect selfnet`

---

## 📊 Monitoring

### View Logs

```bash
# All logs
docker-compose logs -f

# Just server
docker-compose logs -f nro-server

# Just MySQL
docker-compose logs -f nro-mysql
```

### Check Resource Usage

```bash
docker stats nro-server nro-mysql
```

### Access Container Shell

```bash
docker-compose exec nro-server bash
```

---

## 🛑 Common Issues & Fixes

### Issue: "network selfnet not found"

**Fix:**
```bash
docker network create selfnet
docker-compose up -d
```

### Issue: "port already in use"

**Fix:**
```bash
# Check what's using the port
sudo netstat -tulpn | grep 14445

# Either stop that service or change NRO ports in docker-compose.yml
```

### Issue: "permission denied" on data directories

**Fix:**
```bash
sudo chown -R $(id -u):$(id -g) ~/Desktop/selthost/nro/data/
```

### Issue: MySQL container keeps restarting

**Fix:**
```bash
# Check logs
docker-compose logs nro-mysql

# Usually a permission issue - fix ownership
sudo chown -R 1000:1000 ~/Desktop/selthost/nro/data/nro-mysql/

# Restart
docker-compose restart nro-mysql
```

### Issue: Can't connect from game client

**Checklist:**
```bash
# 1. Verify server is running
docker-compose exec nro-server ps aux | grep java

# 2. Check if port is listening
docker-compose exec nro-server netstat -tlnp | grep 14445

# 3. Test local connectivity
telnet localhost 14445

# 4. Verify your local IP
hostname -I
```

---

## 🎮 Client Setup

### Android Client

1. Download NRO APK (see main README.md)
2. Install on Android device
3. Open game
4. Go to Settings → Server
5. Enter server IP: `192.168.x.x:14445`
6. Save and restart game

### iOS Client (if available)

Same steps as Android

---

## 🔐 Security Notes

**Before running:**

1. ⚠️ **Read SECURITY_ANALYSIS.md** - Understand what you're running
2. 🔍 **Inspect downloaded files** - After option 1 & 2, check what was downloaded
3. 📊 **Monitor logs** - Watch for suspicious activity
4. 🌐 **Local network only** - Don't expose to internet without proper security

**Inspect downloaded files:**
```bash
# After option 1 (Download server)
docker-compose exec nro-server bash
cat NRO-Server/start.sh
ls -la NRO-Server/

# After option 2 (Download SQL)
head -100 nro_offline.sql
grep -i "load_file\|into outfile" nro_offline.sql
```

---

## 🧹 Cleanup & Reset

### Stop Containers

```bash
docker-compose down
```

### Complete Reset

```bash
docker-compose down
rm -rf ~/Desktop/selthost/nro/data/
docker-compose up -d
# Then run setup again
```

### Remove Everything

```bash
cd ~/Desktop/selthost
docker-compose down -v
rm -rf nro/
```

---

## 📚 Additional Resources

- **Full Documentation:** [DOCKER.md](DOCKER.md)
- **Security Analysis:** [SECURITY_ANALYSIS.md](SECURITY_ANALYSIS.md)
- **Original README:** [README.md](README.md)

---

## 🆘 Getting Help

**Check logs first:**
```bash
docker-compose logs --tail=100
```

**Common log locations:**
- Container logs: `docker-compose logs`
- MySQL logs: `docker-compose logs nro-mysql`
- Server logs: `docker-compose logs nro-server`

**Gather system info:**
```bash
docker --version
docker-compose --version
docker ps
docker network ls
docker-compose ps
```

---

## ⏭️ Next Steps

Once your server is running:

1. ✅ Test local connectivity
2. ✅ Create player accounts
3. ✅ Configure game settings
4. ✅ Set up regular backups
5. ✅ (Optional) Configure Cloudflare Tunnel for remote access
6. ✅ Monitor with Portainer

**Backup command:**
```bash
tar -czf ~/nro-backup-$(date +%Y%m%d).tar.gz ~/Desktop/selthost/nro/data/
```

---

**Happy Gaming! 🎮**
