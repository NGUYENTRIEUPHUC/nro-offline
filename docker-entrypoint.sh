#!/bin/bash
set -e

echo "==================================="
echo "NRO Offline Server - Docker Edition"
echo "==================================="

# Wait for MySQL to be ready
echo "Waiting for MySQL to be ready..."
until mysql -h"${DB_HOST}" -u"${DB_USER}" -p"${DB_PASSWORD}" -e "SELECT 1" >/dev/null 2>&1; do
  echo "MySQL is unavailable - sleeping"
  sleep 2
done

echo "MySQL is ready!"

# Check if server files exist
if [ ! -d "/app/NRO-Server" ] || [ -z "$(ls -A /app/NRO-Server)" ]; then
  echo "Server files not found. Please run the setup first."
  echo "You can do this by running: docker-compose exec nro-server python3 nro.py"
  echo ""
  echo "Then follow the menu to:"
  echo "  1. Download server files (option 1)"
  echo "  2. Import SQL database (option 2)"
  echo "  3. Start server (option 3)"
  echo ""
  echo "Keeping container alive for manual setup..."
  tail -f /dev/null
else
  echo "Server files found. Starting server..."
  cd /app/NRO-Server
  if [ -f "start.sh" ]; then
    bash start.sh
  else
    # Keep container alive for manual start
    echo "No start.sh found. Keeping container alive for manual operation..."
    tail -f /dev/null
  fi
fi
