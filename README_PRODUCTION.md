# MBA Performance Prediction System - Production Guide

## Overview

This is a production-ready machine learning system that predicts MBA student performance buckets (Low, Medium, High) based on test scores and behavioral data. The system consists of a FastAPI backend and Streamlit frontend.

## Production Architecture

```
├── app/                    # Backend API application
│   ├── main.py            # FastAPI application
│   └── startup.py         # Legacy startup script
├── dashboard/             # Frontend application
│   └── app_v2.py         # Streamlit dashboard
├── models/               # ML models
│   └── final_perf_bucket_model.pkl
├── performance_marketing/ # Secondary model
│   └── performance_marketing_roi_classifier_balanced.joblib
├── docs/                 # Documentation
│   └── final_model_report.json
├── data/                 # Training data
│   └── processed/
├── Dockerfile           # Container configuration
├── docker-compose.yml   # Multi-service deployment
├── requirements.txt     # Python dependencies
└── start.py            # Production startup script
```

## Prerequisites

Before deployment, ensure you have:

- **Python 3.9+** installed
- **Docker and Docker Compose** (for containerized deployment)
- **Required packages** installed: `pip install -r requirements.txt`
- **Model files** present in the `models/` directory
- **Ports 8000 and 8501** available

## Quick Start

### Option 1: One-Command Startup (Recommended)
```bash
python start.py
```

### Option 2: Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up --build

# Or run individual services
docker-compose up backend frontend
```

### Option 3: Manual Deployment
```bash
# Start API backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000

# Start dashboard (in another terminal)
python -m streamlit run dashboard/app_v2.py --server.port 8501 --server.address 0.0.0.0
```

## Access Points

- **Dashboard**: http://localhost:8501 (admin/admin123)
- **API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## Production Features

### Backend API (FastAPI)
- RESTful API with automatic documentation
- Input validation with Pydantic models
- Business logic integration for intuitive predictions
- Health check endpoint for monitoring
- CORS support for cross-origin requests
- Comprehensive error handling

### Frontend Dashboard (Streamlit)
- Professional web interface
- Individual and batch prediction capabilities
- Model performance monitoring
- Authentication system
- Real-time predictions with explanations
- Export functionality for results

### Model Performance
- **Accuracy**: 93.5%
- **ROC-AUC**: 99.7%
- **F1-Score**: 93.4%
- **Model Type**: Logistic Regression with business logic

## API Usage

### Health Check
```bash
curl http://localhost:8000/health
```

### Single Prediction
```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "math_foundation_score": 85.0,
    "data_interpretation_score": 78.0,
    "tech_computing_score": 82.0,
    "verbal_reasoning_score": 88.0,
    "logical_reasoning_score": 80.0,
    "general_reasoning_score": 83.0,
    "test_duration_minutes": 60.0,
    "tab_switch_count": 2,
    "proctoring_risk_score": 0.1
  }'
```

## Docker Deployment

### Development
```bash
docker-compose up --build
```

### Production
```bash
# Use production target
docker build --target production -t mba-prediction-system .
docker run -p 8000:8000 -p 8501:8501 mba-prediction-system
```

## Environment Variables

Create a `.env` file for production configuration:
```env
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_WORKERS=4

# Dashboard Configuration
DASHBOARD_HOST=0.0.0.0
DASHBOARD_PORT=8501

# Model Configuration
MODEL_PATH=models/final_perf_bucket_model.pkl
REPORT_PATH=docs/final_model_report.json

# Security
SECRET_KEY=your-secret-key-here
```

## Monitoring and Health Checks

### Health Endpoints
- `GET /health` - System health and model status
- `GET /business-logic` - Business logic explanation

### Metrics to Monitor
- API response times
- Model prediction accuracy
- System resource usage
- Error rates

## Security Considerations

- Change default credentials (admin/admin123)
- Use environment variables for sensitive data
- Implement proper authentication in production
- Use HTTPS in production environments
- Regular security updates for dependencies

## Scaling Considerations

### Horizontal Scaling
- Use load balancer for multiple API instances
- Separate database for session storage
- Redis for caching predictions

### Vertical Scaling
- Increase worker processes for API
- Optimize model loading and caching
- Use production WSGI server (Gunicorn)

## Backup and Recovery

### Critical Files to Backup
- `models/final_perf_bucket_model.pkl`
- `performance_marketing/performance_marketing_roi_classifier_balanced.joblib`
- `docs/final_model_report.json`
- `data/processed/MBA_Tests_step2_ready.csv`

### Recovery Process
1. Restore model files
2. Verify model integrity
3. Test API endpoints
4. Validate predictions

## Troubleshooting

### Common Issues
1. **Port conflicts**: Check if ports 8000/8501 are available
2. **Model loading errors**: Verify model file exists and is readable
3. **Dependency issues**: Run `pip install -r requirements.txt`
4. **Memory issues**: Monitor system resources during predictions

### Logs
- API logs: Check console output or Docker logs
- Dashboard logs: Streamlit logs in console
- Model logs: Check model loading messages

## Performance Optimization

### Model Optimization
- Model caching in memory
- Batch prediction support
- Feature preprocessing optimization

### API Optimization
- Response compression
- Connection pooling
- Async request handling

## Maintenance

### Regular Tasks
- Monitor model performance
- Update dependencies
- Review and rotate logs
- Backup model files
- Test system functionality

### Model Updates
1. Retrain model with new data
2. Validate performance metrics
3. Deploy new model version
4. Update documentation

## Support

For production support:
1. Check system health endpoints
2. Review application logs
3. Verify model file integrity
4. Test with sample data
5. Contact development team if issues persist

---

**System Status**: Production Ready ✅
**Last Updated**: 2025-01-08
**Version**: 2.0.0
