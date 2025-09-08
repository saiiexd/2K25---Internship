# Deployment Guide
## MBA Performance Prediction System

---

**Project:** MBA Performance Prediction System  
**Company:** Futurense Technologies  
**Developer:** [Your Name]  
**Date:** January 2025  
**Version:** 2.0.0

---

## Table of Contents

1. [Prerequisites](#1-prerequisites)
2. [Local Development Setup](#2-local-development-setup)
3. [Docker Deployment](#3-docker-deployment)
4. [Production Deployment](#4-production-deployment)
5. [Environment Configuration](#5-environment-configuration)
6. [Monitoring and Maintenance](#6-monitoring-and-maintenance)
7. [Troubleshooting](#7-troubleshooting)
8. [Security Considerations](#8-security-considerations)

---

## 1. Prerequisites

### 1.1 System Requirements

**Minimum Requirements**:
- **OS**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 18.04+)
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **CPU**: 2 cores minimum, 4 cores recommended
- **Network**: Internet connection for package installation

**Software Requirements**:
- **Python**: 3.9 or higher
- **Docker**: 20.10+ (for containerized deployment)
- **Docker Compose**: 2.0+ (for multi-service deployment)
- **Git**: 2.30+ (for version control)

### 1.2 Python Dependencies

**Core Dependencies**:
```bash
pip install -r requirements.txt
```

**Key Packages**:
- FastAPI 0.95.0+
- Streamlit 1.25.0+
- scikit-learn 1.1.0+
- pandas 1.5.0+
- numpy 1.21.0+

---

## 2. Local Development Setup

### 2.1 Clone Repository

```bash
git clone [repository-url]
cd mba-performance-prediction
```

### 2.2 Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 2.3 Install Dependencies

```bash
pip install -r requirements.txt
```

### 2.4 Verify Installation

```bash
# Test API imports
python -c "from app.main import app; print('✓ API imports successfully')"

# Test Streamlit imports
python -c "import streamlit; print('✓ Streamlit imports successfully')"

# Test model loading
python -c "import pickle; model = pickle.load(open('models/final_perf_bucket_model.pkl', 'rb')); print('✓ Model loads successfully')"
```

### 2.5 Start Development Server

```bash
# Option 1: One-command startup
python start.py

# Option 2: Manual startup
# Terminal 1 - API Backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 - Dashboard
python -m streamlit run dashboard/app_v2.py --server.port 8501 --server.address 0.0.0.0
```

### 2.6 Access Application

- **Dashboard**: http://localhost:8501
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 3. Docker Deployment

### 3.1 Build Docker Images

```bash
# Build all services
docker-compose build

# Build specific service
docker-compose build backend
docker-compose build frontend
```

### 3.2 Run with Docker Compose

```bash
# Start all services
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### 3.3 Production Docker Build

```bash
# Build production image
docker build --target production -t mba-prediction-system .

# Run production container
docker run -p 8000:8000 -p 8501:8501 mba-prediction-system
```

### 3.4 Docker Configuration

**docker-compose.yml**:
```yaml
version: '3.8'

services:
  backend:
    build:
      context: .
      target: backend
    ports:
      - "8000:8000"
    volumes:
      - ./models:/app/models
      - ./docs:/app/docs
    environment:
      - PYTHONPATH=/app
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
    restart: unless-stopped

  frontend:
    build:
      context: .
      target: frontend
    ports:
      - "8501:8501"
    volumes:
      - ./models:/app/models
      - ./docs:/app/docs
    environment:
      - PYTHONPATH=/app
    depends_on:
      backend:
        condition: service_healthy
    restart: unless-stopped
```

---

## 4. Production Deployment

### 4.1 Cloud Deployment Options

#### AWS Deployment
```bash
# Using AWS ECS
aws ecs create-cluster --cluster-name mba-prediction
aws ecs register-task-definition --cli-input-json file://task-definition.json
aws ecs create-service --cluster mba-prediction --service-name mba-prediction-service
```

#### Google Cloud Platform
```bash
# Using Cloud Run
gcloud run deploy mba-prediction-api --source . --platform managed --region us-central1
gcloud run deploy mba-prediction-dashboard --source . --platform managed --region us-central1
```

#### Azure Deployment
```bash
# Using Container Instances
az container create --resource-group myResourceGroup --name mba-prediction --image mba-prediction-system
```

### 4.2 On-Premises Deployment

#### Server Setup
```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/2.0.1/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Deploy application
docker-compose up -d
```

#### Nginx Reverse Proxy
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location /api/ {
        proxy_pass http://localhost:8000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location / {
        proxy_pass http://localhost:8501/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 5. Environment Configuration

### 5.1 Environment Variables

Create `.env` file:
```env
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4
API_RELOAD=false

# Dashboard Configuration
DASHBOARD_HOST=0.0.0.0
DASHBOARD_PORT=8501

# Model Configuration
MODEL_PATH=models/final_perf_bucket_model.pkl
REPORT_PATH=docs/final_model_report.json

# Security
SECRET_KEY=your-secret-key-here
ADMIN_USERNAME=admin
ADMIN_PASSWORD=admin123

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# Database (if using)
DATABASE_URL=sqlite:///./app.db
```

### 5.2 Configuration Files

**app_config.json**:
```json
{
  "api": {
    "host": "0.0.0.0",
    "port": 8000,
    "workers": 4,
    "reload": false
  },
  "dashboard": {
    "host": "0.0.0.0",
    "port": 8501
  },
  "model": {
    "path": "models/final_perf_bucket_model.pkl",
    "cache": true,
    "timeout": 30
  },
  "security": {
    "secret_key": "your-secret-key",
    "admin_username": "admin",
    "admin_password": "admin123"
  }
}
```

---

## 6. Monitoring and Maintenance

### 6.1 Health Monitoring

**Health Check Endpoints**:
```bash
# API Health
curl http://localhost:8000/health

# Expected Response
{
  "status": "healthy",
  "model_version": "v2.0",
  "training_date": "2025-01-08",
  "expected_accuracy": 0.935,
  "model_type": "logistic_regression",
  "feature_count": 17
}
```

### 6.2 Log Monitoring

**Log Locations**:
- **API Logs**: Console output or configured log file
- **Dashboard Logs**: Streamlit console output
- **Docker Logs**: `docker-compose logs -f`

**Log Analysis**:
```bash
# View recent logs
docker-compose logs --tail=100

# Follow logs in real-time
docker-compose logs -f

# Filter error logs
docker-compose logs | grep ERROR
```

### 6.3 Performance Monitoring

**Key Metrics to Monitor**:
- API response time
- Memory usage
- CPU usage
- Disk space
- Model prediction accuracy

**Monitoring Commands**:
```bash
# Check container resource usage
docker stats

# Check disk space
df -h

# Check memory usage
free -h

# Check API response time
curl -w "@curl-format.txt" -o /dev/null -s http://localhost:8000/health
```

### 6.4 Backup and Recovery

**Backup Strategy**:
```bash
# Backup model files
tar -czf model-backup-$(date +%Y%m%d).tar.gz models/

# Backup configuration
tar -czf config-backup-$(date +%Y%m%d).tar.gz .env app_config.json

# Backup data
tar -czf data-backup-$(date +%Y%m%d).tar.gz data/
```

**Recovery Process**:
```bash
# Restore from backup
tar -xzf model-backup-20250108.tar.gz
tar -xzf config-backup-20250108.tar.gz
tar -xzf data-backup-20250108.tar.gz

# Restart services
docker-compose restart
```

---

## 7. Troubleshooting

### 7.1 Common Issues

#### Port Already in Use
```bash
# Check what's using the port
netstat -tulpn | grep :8000
netstat -tulpn | grep :8501

# Kill process using port
sudo kill -9 $(lsof -t -i:8000)
sudo kill -9 $(lsof -t -i:8501)
```

#### Model Loading Errors
```bash
# Check model file exists
ls -la models/final_perf_bucket_model.pkl

# Check file permissions
chmod 644 models/final_perf_bucket_model.pkl

# Test model loading
python -c "import pickle; pickle.load(open('models/final_perf_bucket_model.pkl', 'rb'))"
```

#### Docker Issues
```bash
# Clean up Docker
docker system prune -a

# Rebuild images
docker-compose build --no-cache

# Check container logs
docker-compose logs backend
docker-compose logs frontend
```

### 7.2 Performance Issues

#### Slow API Response
```bash
# Check API health
curl http://localhost:8000/health

# Monitor resource usage
docker stats

# Check for memory leaks
docker-compose logs | grep "Memory"
```

#### High Memory Usage
```bash
# Check memory usage
free -h
docker stats

# Restart services
docker-compose restart

# Scale down if needed
docker-compose down
docker-compose up -d --scale backend=1
```

### 7.3 Debugging

**Enable Debug Mode**:
```bash
# Set debug environment
export DEBUG=true
export LOG_LEVEL=DEBUG

# Start with debug logging
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --log-level debug
```

**Check System Status**:
```bash
# System information
uname -a
python --version
docker --version
docker-compose --version

# Service status
docker-compose ps
systemctl status docker
```

---

## 8. Security Considerations

### 8.1 Production Security

**Change Default Credentials**:
```bash
# Update admin credentials
export ADMIN_USERNAME=your-username
export ADMIN_PASSWORD=your-secure-password
```

**Enable HTTPS**:
```bash
# Generate SSL certificates
openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -days 365 -nodes

# Update nginx configuration for HTTPS
```

**Firewall Configuration**:
```bash
# Allow only necessary ports
sudo ufw allow 22    # SSH
sudo ufw allow 80    # HTTP
sudo ufw allow 443   # HTTPS
sudo ufw enable
```

### 8.2 Data Security

**File Permissions**:
```bash
# Set proper permissions
chmod 600 .env
chmod 644 models/*.pkl
chmod 755 app/
chmod 755 dashboard/
```

**Backup Security**:
```bash
# Encrypt backups
gpg --symmetric --cipher-algo AES256 model-backup.tar.gz
```

---

## Conclusion

This deployment guide provides comprehensive instructions for deploying the MBA Performance Prediction System in various environments. Follow the appropriate section based on your deployment needs and environment.

For additional support or questions, refer to the troubleshooting section or contact the development team.

---

**Document Version**: 2.0.0  
**Last Updated**: January 8, 2025  
**Next Review**: March 8, 2025
