# NRO Offline Server - Deployment Checklist

Use this checklist to ensure a successful deployment.

---

## 📋 Pre-Deployment Checklist

### System Requirements

- [ ] Zorin OS / Ubuntu / Debian-based Linux
- [ ] Docker installed and running
- [ ] Docker Compose installed (or Docker Compose plugin)
- [ ] Minimum 2GB RAM available
- [ ] Minimum 5GB disk space available
- [ ] User has docker permissions (in docker group)

**Test command:**
```bash
./test-setup.sh
```

---

### Environment Setup

- [ ] Selfhost directory exists at `~/Desktop/selthost/`
- [ ] `.env` file exists in selfhost directory
- [ ] PUID and PGID configured in `.env`
- [ ] Timezone (TZ) configured in `.env`
- [ ] NRO_MYSQL_ROOT_PASSWORD added to `.env`
- [ ] NRO_MYSQL_PASSWORD added to `.env`

**Generate passwords:**
```bash
openssl rand -base64 32
```

---

### Network Configuration

- [ ] `selfnet` Docker network exists
- [ ] Ports 14445 and 14444 are available
- [ ] No firewall blocking internal Docker traffic

**Create network:**
```bash
docker network create selfnet
```

**Check ports:**
```bash
sudo netstat -tulpn | grep -E "14445|14444"
```

---

### Repository Setup

- [ ] Repository cloned to `~/Desktop/selthost/nro/`
- [ ] Checked out correct branch
- [ ] All required files present (run `./test-setup.sh`)
- [ ] Scripts are executable (`chmod +x *.sh`)

**Clone command:**
```bash
cd ~/Desktop/selthost
git clone https://github.com/Thien-dtu/nro-offline.git nro
cd nro
git checkout claude/define-project-purpose-018SJAhXmvyN3b5c6Vq1D4Mx
```

---

## 🚀 Deployment Checklist

### Phase 1: Build

- [ ] Docker Compose configuration validated
- [ ] Docker images built successfully
- [ ] No build errors in logs

**Commands:**
```bash
docker-compose config
docker-compose build
```

---

### Phase 2: Start Containers

- [ ] Containers started without errors
- [ ] MySQL container is healthy
- [ ] NRO server container is running
- [ ] Both containers on `selfnet` network

**Commands:**
```bash
docker-compose up -d
docker-compose ps
docker inspect nro-mysql | grep Health
```

**Expected output:**
```
NAME         STATUS                    PORTS
nro-mysql    Up X minutes (healthy)    3306/tcp
nro-server   Up X minutes              0.0.0.0:14444->14444/tcp, 0.0.0.0:14445->14445/tcp
```

---

### Phase 3: Initial Server Setup

- [ ] Accessed NRO setup menu successfully
- [ ] Downloaded server files (option 1)
- [ ] Extracted NRO-Server directory
- [ ] Downloaded SQL file (option 2)
- [ ] Imported SQL to MySQL database
- [ ] Started game server (option 3)

**Commands:**
```bash
docker-compose exec nro-server python3 nro_deobfuscated.py
```

---

### Phase 4: Verification

- [ ] No errors in server logs
- [ ] Java process is running
- [ ] Ports are listening (14445, 14444)
- [ ] MySQL connection is working
- [ ] Server files exist in `/app/NRO-Server/`

**Verification commands:**
```bash
# Check server process
docker-compose exec nro-server ps aux | grep java

# Check listening ports
docker-compose exec nro-server netstat -tlnp

# Check logs
docker-compose logs --tail=50 nro-server

# Check files
docker-compose exec nro-server ls -la /app/NRO-Server/
```

---

### Phase 5: Network Testing

- [ ] Found local server IP address
- [ ] Ports accessible from local network
- [ ] Game client can connect
- [ ] Can create/login to account

**Get local IP:**
```bash
hostname -I | awk '{print $1}'
```

**Test connectivity:**
```bash
telnet YOUR_LOCAL_IP 14445
```

---

## 🔐 Security Checklist

### Pre-Deployment Security

- [ ] Read `SECURITY_ANALYSIS.md` completely
- [ ] Understand risks of running obfuscated code
- [ ] Using deobfuscated version (`nro_deobfuscated.py`)
- [ ] Strong MySQL passwords generated
- [ ] Passwords stored securely

---

### Post-Deployment Security

- [ ] Inspected downloaded server files
- [ ] Reviewed `start.sh` script
- [ ] Checked SQL file for suspicious commands
- [ ] No unexpected network connections
- [ ] Server logs show normal activity

**Inspection commands:**
```bash
# Check start.sh
docker-compose exec nro-server cat NRO-Server/start.sh

# Check SQL file
docker-compose exec nro-server head -100 nro_offline.sql
docker-compose exec nro-server grep -i "load_file\|into outfile\|create function" nro_offline.sql

# Monitor network
docker-compose exec nro-server netstat -tupn
```

---

### Ongoing Security

- [ ] Monitor logs regularly
- [ ] Keep containers updated
- [ ] Regular backups configured
- [ ] Not exposed to internet (local network only)
- [ ] Firewall rules configured (if needed)

---

## 📊 Monitoring Checklist

### Container Health

- [ ] Both containers show "Up" status
- [ ] MySQL shows "(healthy)" status
- [ ] No continuous restarts
- [ ] Resource usage is normal (<50% allocated)

**Check commands:**
```bash
docker-compose ps
docker stats nro-server nro-mysql
```

---

### Logs Monitoring

- [ ] No errors in MySQL logs
- [ ] No errors in server logs
- [ ] No suspicious connection attempts
- [ ] Server startup completed successfully

**Log commands:**
```bash
docker-compose logs --tail=100
docker-compose logs -f nro-server
```

---

### Portainer Integration

- [ ] Can see containers in Portainer
- [ ] Container stats visible
- [ ] Can access logs via Portainer
- [ ] No alerts or warnings

**Access Portainer:**
Your existing Portainer instance → Containers → Look for `nro-server` and `nro-mysql`

---

## 💾 Backup Checklist

### Initial Backup

- [ ] Server files backed up
- [ ] MySQL database exported
- [ ] Configuration files saved
- [ ] Environment variables documented

**Backup commands:**
```bash
# Full backup
tar -czf ~/nro-backup-$(date +%Y%m%d).tar.gz ~/Desktop/selthost/nro/data/

# Database backup
docker-compose exec nro-mysql mysqldump -u nro_user -p${NRO_MYSQL_PASSWORD} nro > ~/nro-db-backup-$(date +%Y%m%d).sql
```

---

### Backup Schedule

- [ ] Automated backup script created
- [ ] Backup location decided
- [ ] Backup retention policy set
- [ ] Test restore performed

---

## 🎮 Client Configuration Checklist

### Game Client Setup

- [ ] NRO APK downloaded
- [ ] APK installed on Android device
- [ ] Server IP configured in game
- [ ] Port configured (14445)
- [ ] Connection tested successfully

---

## 📝 Documentation Checklist

### Files to Keep

- [ ] Copy of `.env` file (secure location)
- [ ] MySQL passwords documented (secure location)
- [ ] Server IP address noted
- [ ] Backup locations documented
- [ ] Contact info for troubleshooting

---

## ✅ Final Verification

Before marking deployment as complete:

- [ ] Server is accessible from local network
- [ ] Game client can connect
- [ ] Can create/login accounts
- [ ] Game is playable
- [ ] No errors in logs
- [ ] Backups working
- [ ] Monitoring in place
- [ ] Security measures implemented
- [ ] Documentation complete

---

## 🎉 Post-Deployment

### Success Criteria

✅ All checkboxes above are checked
✅ Server is stable for 24 hours
✅ No unexpected errors in logs
✅ Players can connect and play
✅ Backups are automated

### Next Steps

1. Configure regular maintenance schedule
2. Set up monitoring alerts
3. Plan for updates
4. Create player documentation
5. (Optional) Set up Cloudflare Tunnel for remote access

---

## 📞 Troubleshooting Reference

If any checklist item fails, refer to:

- **Quick fixes:** [QUICKSTART.md](QUICKSTART.md#common-issues--fixes)
- **Detailed troubleshooting:** [DOCKER.md](DOCKER.md#troubleshooting)
- **Security concerns:** [SECURITY_ANALYSIS.md](SECURITY_ANALYSIS.md)

**Common issues:**
```bash
# Container won't start
docker-compose logs CONTAINER_NAME

# Network issues
docker network inspect selfnet

# Permission errors
sudo chown -R $(id -u):$(id -g) ~/Desktop/selthost/nro/data/

# Reset everything
docker-compose down
rm -rf ~/Desktop/selthost/nro/data/
docker-compose up -d
```

---

## 📅 Maintenance Schedule

### Daily
- [ ] Check container status
- [ ] Review logs for errors

### Weekly
- [ ] Backup database
- [ ] Check disk space
- [ ] Review resource usage

### Monthly
- [ ] Update Docker images
- [ ] Test backup restore
- [ ] Review security logs

---

**Deployment Date:** _______________

**Deployed By:** _______________

**Server IP:** _______________

**Notes:** _______________________________________________

________________________________________________________

________________________________________________________
