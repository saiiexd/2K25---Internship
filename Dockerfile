# Multi-stage Dockerfile for Performance Bucket Prediction
# Stage 1: Base image with dependencies
FROM python:3.9-slim as base

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV DEBIAN_FRONTEND=noninteractive

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Stage 2: FastAPI Backend
FROM base as backend

# Copy application code
COPY app/ ./app/
COPY models/ ./models/
COPY docs/ ./docs/
COPY dashboard/ ./dashboard/

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# Stage 3: Streamlit Frontend
FROM base as frontend

# Copy frontend code
COPY dashboard/ ./dashboard/

# Expose port
EXPOSE 8501

# Run Streamlit
CMD ["streamlit", "run", "dashboard/app_v2.py", "--server.port", "8501", "--server.address", "0.0.0.0"]

# Stage 4: Production (combined)
FROM base as production

# Copy all application code
COPY app/ ./app/
COPY models/ ./models/
COPY docs/ ./docs/
COPY dashboard/ ./dashboard/

# Create startup script
RUN echo '#!/bin/bash\n\
echo "Starting FastAPI backend..."\n\
uvicorn app.main:app --host 0.0.0.0 --port 8000 &\n\
echo "Starting Streamlit frontend..."\n\
streamlit run dashboard/app_v2.py --server.port 8501 --server.address 0.0.0.0\n\
wait' > /app/start.sh && chmod +x /app/start.sh

# Expose ports
EXPOSE 8000 8501

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Run both services
CMD ["/app/start.sh"]
