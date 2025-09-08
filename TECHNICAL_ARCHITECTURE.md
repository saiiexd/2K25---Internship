# Technical Architecture Documentation
## MBA Performance Prediction System

---

**Project:** MBA Performance Prediction System  
**Company:** Futurense Technologies  
**Developer:** [Your Name]  
**Date:** January 2025  
**Version:** 2.0.0

---

## Table of Contents

1. [System Overview](#1-system-overview)
2. [Architecture Diagram](#2-architecture-diagram)
3. [Component Details](#3-component-details)
4. [Data Flow](#4-data-flow)
5. [API Design](#5-api-design)
6. [Database Schema](#6-database-schema)
7. [Security Architecture](#7-security-architecture)
8. [Deployment Architecture](#8-deployment-architecture)
9. [Performance Considerations](#9-performance-considerations)
10. [Monitoring and Logging](#10-monitoring-and-logging)

---

## 1. System Overview

### 1.1 High-Level Architecture

The MBA Performance Prediction System follows a microservices architecture with the following key components:

- Frontend Layer: Streamlit-based web dashboard
- API Layer: FastAPI-based REST API
- ML Layer: scikit-learn model serving
- Data Layer: File-based storage (CSV, JSON)
- Infrastructure Layer: Docker containerization

### 1.2 Design Principles

- Separation of Concerns: Clear separation between frontend, API, and ML components
- Scalability: Horizontal scaling capability through containerization
- Maintainability: Modular design with comprehensive documentation
- Reliability: Health checks and error handling
- Security: Input validation and authentication

---

## 2. Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interface Layer                     │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐                    │
│  │   Web Browser   │    │   Mobile App    │                    │
│  │   (Future)      │    │   (Future)      │                    │
│  └─────────────────┘    └─────────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Application Layer                          │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐                    │
│  │  Streamlit      │    │   FastAPI       │                    │
│  │  Dashboard      │    │   REST API      │                    │
│  │  (Port 8501)    │    │   (Port 8000)   │                    │
│  └─────────────────┘    └─────────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Business Logic Layer                         │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐                    │
│  │  Prediction     │    │  Business       │                    │
│  │  Engine         │    │  Logic Rules    │                    │
│  └─────────────────┘    └─────────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Machine Learning Layer                       │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐                    │
│  │  Model          │    │  Feature        │                    │
│  │  Serving        │    │  Engineering    │                    │
│  └─────────────────┘    └─────────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                        Data Layer                               │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐                    │
│  │  Model Files    │    │  Training Data  │                    │
│  │  (.pkl, .joblib)│    │  (.csv)         │                    │
│  └─────────────────┘    └─────────────────┘                    │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Component Details

### 3.1 Frontend Component (Streamlit Dashboard)

Technology: Streamlit  
Port: 8501  
Purpose: User interface for predictions and system management

Key Features:
- Individual prediction interface
- Batch processing capabilities
- Model performance monitoring
- Settings and configuration
- Authentication system

File Structure:
```
dashboard/
├── app_v2.py              # Main dashboard application
└── components/            # Reusable UI components (future)
    ├── prediction_form.py
    ├── results_display.py
    └── charts.py
```

### 3.2 API Component (FastAPI Backend)

Technology: FastAPI  
Port: 8000  
Purpose: REST API for prediction services

Key Features:
- RESTful API endpoints
- Input validation with Pydantic
- Automatic API documentation
- Health monitoring
- CORS support

File Structure:
```
app/
├── main.py                # Main FastAPI application
├── models/                # Pydantic models
│   ├── prediction.py
│   └── health.py
├── services/              # Business logic
│   ├── prediction.py
│   └── model_service.py
└── utils/                 # Utility functions
    ├── feature_engineering.py
    └── business_logic.py
```

### 3.3 ML Component (Model Serving)

Technology: scikit-learn  
Purpose: Machine learning model serving and prediction

Key Features:
- Model loading and caching
- Feature preprocessing
- Prediction generation
- Business logic integration
- Model metadata management

Model Files:
```
models/
├── final_perf_bucket_model.pkl    # Main prediction model
└── metadata/
    └── model_info.json           # Model metadata
```

### 3.4 Data Component (File Storage)

Technology: File-based storage  
Purpose: Data persistence and model storage

Data Files:
```
MBA_tests/                          # Data analysis and EDA
├── MBA_tests_EDA.ipynb            # Jupyter notebook with analysis
├── MBA_Tests_cleaned.csv          # Cleaned dataset
├── MBA_Tests_EDA_Report_Detailed.pdf # EDA report
└── Graphs/                        # Visualization outputs
    ├── plot_corr_heatmap.png      # Correlation analysis
    ├── plot_dist_*.png            # Score distributions
    └── plot_scatter_*.png         # Scatter plots

data/
├── processed/
│   └── MBA_Tests_step2_ready.csv  # Model-ready dataset
├── models/
│   └── final_perf_bucket_model.pkl # Trained model
└── docs/
    └── final_model_report.json    # Model documentation
```

---

## 4. Data Flow

### 4.1 Prediction Request Flow

```
1. User Input → Streamlit Dashboard
2. Dashboard → FastAPI API (HTTP POST)
3. API → Input Validation (Pydantic)
4. API → Feature Engineering
5. API → Model Prediction
6. API → Business Logic Processing
7. API → Response Generation
8. API → Dashboard (HTTP Response)
9. Dashboard → Results Display
```

### 4.2 Batch Processing Flow

```
1. CSV Upload → Streamlit Dashboard
2. Dashboard → Data Validation
3. Dashboard → Batch API Calls
4. API → Individual Predictions
5. API → Results Aggregation
6. API → Dashboard (Batch Response)
7. Dashboard → Results Export
```

---

## 5. API Design

### 5.1 REST API Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/` | API information | None | API info |
| GET | `/health` | Health check | None | Health status |
| POST | `/predict` | Single prediction | PredictionInput | PredictionResponse |
| GET | `/business-logic` | Business logic info | None | Business rules |
| GET | `/docs` | API documentation | None | Swagger UI |

### 5.2 Data Models

#### PredictionInput
```json
{
  "math_foundation_score": 85.0,
  "data_interpretation_score": 78.0,
  "tech_computing_score": 82.0,
  "verbal_reasoning_score": 88.0,
  "logical_reasoning_score": 80.0,
  "general_reasoning_score": 83.0,
  "test_duration_minutes": 60.0,
  "tab_switch_count": 2,
  "proctoring_risk_score": 0.1
}
```

#### PredictionResponse
```json
{
  "model_version": "v2.0",
  "prediction": "High",
  "probabilities": {
    "Low": 0.05,
    "Medium": 0.15,
    "High": 0.80
  },
  "top_features": ["verbal_reasoning_score", "math_foundation_score"],
  "confidence_score": 0.80,
  "business_logic_explanation": "High scores with consistent performance",
  "timestamp": "2025-01-08T10:30:00Z"
}
```

---

## 6. Database Schema

### 6.1 File-Based Storage

The system uses file-based storage for simplicity and portability:

#### Model Storage
```
models/
├── final_perf_bucket_model.pkl    # Main model (pickle format)
├── performance_marketing/
│   └── performance_marketing_roi_classifier_balanced.joblib
└── metadata/
    └── model_info.json           # Model metadata
```

#### Data Storage
```
data/
├── processed/
│   └── MBA_Tests_step2_ready.csv  # Training data
├── raw/                           # Raw data (if needed)
└── exports/                       # Generated reports
```

#### Configuration Storage
```
config/
├── app_config.json               # Application configuration
├── model_config.json            # Model configuration
└── deployment_config.json       # Deployment settings
```

---

## 7. Security Architecture

### 7.1 Authentication

Current Implementation:
- Simple username/password authentication
- Session-based authentication
- Default credentials: admin/admin123

Security Measures:
- Input validation and sanitization
- CORS configuration
- Error handling without information leakage
- Secure file handling

### 7.2 Data Security

Data Protection:
- No sensitive data storage
- Input validation on all endpoints
- Secure file upload handling
- Error logging without sensitive information

### 7.3 Future Security Enhancements

Planned Improvements:
- JWT token authentication
- Role-based access control
- API rate limiting
- HTTPS enforcement
- Data encryption at rest

---

## 8. Deployment Architecture

### 8.1 Docker Configuration

Multi-Stage Dockerfile:
```dockerfile
# Stage 1: Base image with dependencies
FROM python:3.9-slim as base

# Stage 2: FastAPI Backend
FROM base as backend

# Stage 3: Streamlit Frontend  
FROM base as frontend

# Stage 4: Production (combined)
FROM base as production
```

### 8.2 Docker Compose Services

```yaml
services:
  backend:
    build:
      target: backend
    ports:
      - "8000:8000"
    volumes:
      - ./models:/app/models
      - ./docs:/app/docs

  frontend:
    build:
      target: frontend
    ports:
      - "8501:8501"
    depends_on:
      - backend
```

### 8.3 Production Deployment

Deployment Options:
- Docker Compose (development)
- Kubernetes (production)
- Cloud platforms (AWS, GCP, Azure)
- On-premises servers

---

## 9. Performance Considerations

### 9.1 Model Performance

Optimization Strategies:
- Model caching in memory
- Feature preprocessing optimization
- Batch prediction support
- Async request handling

### 9.2 API Performance

Performance Metrics:
- Response time: < 200ms
- Throughput: 100+ requests/minute
- Memory usage: < 512MB
- CPU usage: < 50% under normal load

### 9.3 Scalability

Scaling Strategies:
- Horizontal scaling with load balancer
- Model serving optimization
- Database connection pooling
- Caching strategies

---

## 10. Monitoring and Logging

### 10.1 Health Monitoring

Health Check Endpoints:
- `/health` - System health status
- Model loading status
- Memory and CPU usage
- Response time metrics

### 10.2 Logging Strategy

Log Levels:
- INFO: Normal operations
- WARNING: Potential issues
- ERROR: Error conditions
- DEBUG: Detailed debugging

Log Destinations:
- Console output
- File logging (future)
- Centralized logging (future)

### 10.3 Metrics Collection

Key Metrics:
- API response times
- Prediction accuracy
- System resource usage
- Error rates
- User activity

---

## Conclusion

This technical architecture provides a robust foundation for the MBA Performance Prediction System. The modular design ensures maintainability, while the containerized deployment enables scalability and portability across different environments.

The architecture supports current requirements while providing a clear path for future enhancements and scaling as the system grows in usage and complexity.

---

**Document Version**: 2.0.0  
**Last Updated**: January 8, 2025  
**Next Review**: March 8, 2025
