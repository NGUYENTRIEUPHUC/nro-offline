# Security Analysis of nro.py

**Date:** 2025-11-17
**Analyzed File:** nro.py (obfuscated version)
**Deobfuscated Version:** nro_deobfuscated.py

---

## Executive Summary

The `nro.py` file uses **heavy obfuscation** (base64 + zlib encoding) which is a **red flag** for security. After deobfuscation, the code appears to be a **legitimate server setup script** with no obvious malicious behavior, but there are **security concerns** you should be aware of.

## What the Code Does

The script provides an interactive menu with 4 options:

1. **Download and Install Server** - Downloads a ZIP file from GitHub and extracts it
2. **Download and Import SQL** - Downloads SQL file and imports it to MySQL database
3. **Start Server** - Runs the `start.sh` script from extracted files
4. **Exit** - Exits the program

## Deobfuscation Results

### Obfuscated URLs Found:

```python
# Server files download URL
SERVER_ZIP_URL = 'https://github.com/NGUYENTRIEUPHUC/nro-offline/releases/download/SOURCE/NRO.OFFLINE.zip'

# SQL database download URL
SQL_FILE_URL = 'https://github.com/NGUYENTRIEUPHUC/nro-offline/releases/download/SOURCE/solomon.1.sql'
```

### Key Functions:

- `download_file()` - Downloads files from URLs using requests library
- `extract_zip()` - Extracts ZIP archives
- `import_sql()` - Connects to MySQL and imports SQL statements
- `start_server()` - Executes `NRO-Server/start.sh` bash script
- `show_menu()` - Interactive menu loop

## Security Concerns

### 🔴 HIGH RISK

1. **Obfuscated Code**
   - Legitimate projects rarely obfuscate code
   - Makes auditing difficult
   - Often used to hide malicious intent
   - **Why was it obfuscated?** Unclear.

2. **Downloads and Executes External Code**
   - Downloads ZIP file from GitHub releases
   - Extracts and **executes `start.sh` without validation**
   - No checksum verification
   - No signature verification
   - **Risk:** If the GitHub release is compromised, your server is compromised

3. **SQL Execution Without Validation**
   - Downloads SQL file and executes all statements
   - No input validation or sanitization
   - Could execute malicious SQL commands
   - **Risk:** Database compromise, data loss

### 🟡 MEDIUM RISK

4. **Hardcoded Download URLs**
   - URLs point to specific GitHub repository
   - Not using official/verified sources
   - Repository owner: NGUYENTRIEUPHUC
   - **Risk:** Dependency on third-party repository

5. **No Error Handling**
   - Limited error handling in download/extract functions
   - Could leave system in inconsistent state

6. **MySQL Credentials in Plain Text**
   - Prompts user for credentials (good)
   - But stores in variables during execution
   - **Risk:** Memory dump could expose credentials

## Files Downloaded

Based on deobfuscation, the script downloads:

1. **NRO.OFFLINE.zip** (~size unknown)
   - Contains game server files
   - Includes `start.sh` which gets executed

2. **solomon.1.sql** (~size unknown)
   - SQL database dump
   - Gets imported directly to MySQL

## Recommendations

### ✅ SAFE ALTERNATIVE - Use Deobfuscated Version

I've created `nro_deobfuscated.py` which:
- Does exactly the same thing
- Is fully readable
- Can be audited
- No hidden behavior

**Recommendation:** Use the deobfuscated version instead!

### 🔒 Security Best Practices

1. **Verify Downloaded Files**
   ```bash
   # Before running, check what was downloaded:
   unzip -l NRO.zip
   cat NRO-Server/start.sh
   head -n 50 solomon.1.sql
   ```

2. **Inspect start.sh Before Running**
   ```bash
   # Check what the startup script does:
   cat NRO-Server/start.sh
   ```

3. **Review SQL File**
   ```bash
   # Check SQL file for suspicious commands:
   grep -i "into outfile\|load_file\|create function" solomon.1.sql
   ```

4. **Use Dedicated Database**
   - Don't use your main MySQL instance
   - Use the Docker MySQL container (isolated)
   - Use strong passwords from environment variables

5. **Network Isolation**
   - Run in Docker on isolated network (you're already doing this ✅)
   - Don't expose to internet until verified safe

6. **Monitor Server Activity**
   ```bash
   # Watch what the server does:
   docker-compose logs -f nro-server

   # Check network connections:
   docker exec nro-server netstat -tupln
   ```

## Red Flags to Watch For

When you run the server, watch for:

❌ **Outbound connections** to unknown IPs
❌ **File system access** outside /app directory
❌ **Privilege escalation** attempts
❌ **Cryptocurrency mining** (high CPU usage)
❌ **Port scanning** activity
❌ **Suspicious cron jobs** or scheduled tasks

## Verification Steps

Before trusting this code:

1. **Check the GitHub repository**
   ```bash
   # Check repository age, commits, issues
   # Look for community feedback
   # Check for security reports
   ```

2. **Scan downloaded files**
   ```bash
   # Use VirusTotal or similar
   # Scan the ZIP file
   # Scan extracted files
   ```

3. **Test in isolated environment first**
   ```bash
   # Use a test VM or container
   # Monitor all activity
   # Check for suspicious behavior
   ```

## Conclusion

### Is it Malware?

**Verdict: Unclear / Suspicious**

- ✅ Code functionality appears legitimate
- ✅ Downloads from public GitHub repository
- ❌ Heavy obfuscation is suspicious
- ❌ No explanation for obfuscation
- ❌ Executes external code without verification

### Should You Run It?

**Recommendation: Proceed with Caution**

1. ✅ **USE** the deobfuscated version (`nro_deobfuscated.py`)
2. ✅ **RUN** in Docker (isolated environment)
3. ✅ **MONITOR** all server activity
4. ✅ **INSPECT** downloaded files before running
5. ❌ **DON'T** run on production server without verification
6. ❌ **DON'T** use alongside sensitive data/services

### Final Notes

The obfuscation is the biggest red flag. **Legitimate open-source projects don't hide their code.** While the deobfuscated functionality seems benign, always maintain a healthy skepticism when running untrusted code on your infrastructure.

**Your instinct to question obfuscated code was 100% correct!** 🎯

---

## Next Steps

1. Review `nro_deobfuscated.py`
2. Replace `nro.py` with deobfuscated version
3. Manually download and inspect the files first
4. Run in isolated Docker environment
5. Monitor closely for suspicious activity

## Questions?

If you notice anything suspicious during testing:
1. Stop the containers immediately
2. Check logs: `docker-compose logs`
3. Inspect network activity
4. Review file system changes
