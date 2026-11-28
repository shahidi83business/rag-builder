def get_dockerfile_content() -> str:
    """تولید محتوای Dockerfile بهینه برای استقرار سرویس."""
    return """FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
"""

def get_docker_compose_content(project_name: str, infrastructure_mode: str) -> str:
    """تولید docker-compose.yml در صورتی که نیاز به سرویس‌های کمکی لوکال باشد."""
    if infrastructure_mode == "self_hosted":
        return f"""version: '3.8'

services:
  qdrant:
    image: qdrant/qdrant:latest
    container_name: {project_name}_qdrant
    ports:
      - "6333:6333"
      - "6334:6334"
    volumes:
      - ./qdrant_storage:/qdrant/storage
    restart: unless-stopped

  rag-api:
    build: .
    container_name: {project_name}_api
    ports:
      - "8000:8000"
    env_file:
      - .env
    environment:
      - QDRANT_URL=http://qdrant:6333
    depends_on:
      - qdrant
    restart: unless-stopped
"""
    return f"""version: '3.8'

services:
  rag-api:
    build: .
    container_name: {project_name}_api
    ports:
      - "8000:8000"
    env_file:
      - .env
    restart: unless-stopped
"""