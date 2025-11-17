FROM ubuntu:22.04

# Avoid interactive prompts
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# Install dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    openjdk-17-jdk \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy project files
COPY nro.py /app/
COPY install.sh /app/
COPY README.md /app/
COPY docker-entrypoint.sh /app/

# Install Python dependencies
RUN pip3 install --no-cache-dir \
    requests \
    tqdm \
    colorama \
    pymysql \
    gdown \
    licensing \
    mysql-connector-python

# Expose default ports (adjust based on actual game server port)
# Common ports for game servers: 14445, 14444, etc.
EXPOSE 14445 14444

# Create data directory for persistence
RUN mkdir -p /app/data /app/NRO-Server

# Set Java home
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
ENV PATH="$JAVA_HOME/bin:$PATH"

# Install MySQL client for healthcheck
RUN apt-get update && apt-get install -y default-mysql-client && rm -rf /var/lib/apt/lists/*

# Make entrypoint executable
RUN chmod +x /app/docker-entrypoint.sh

# Default command (interactive mode for setup)
ENTRYPOINT ["/app/docker-entrypoint.sh"]
