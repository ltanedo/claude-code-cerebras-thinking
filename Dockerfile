FROM ghcr.io/astral-sh/uv:python3.11-bookworm-slim

# Install build dependencies for native extensions
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy the project into the image
ADD . /app

# Sync the project into a new environment
WORKDIR /app
RUN uv sync --locked

CMD ["uv", "run", "start_proxy.py"]
