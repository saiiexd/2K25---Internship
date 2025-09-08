# MBA Performance Prediction System

A machine learning system that predicts MBA test performance buckets (Low, Medium, High) based on student test scores and behavior data.

## What It Does

This system analyzes MBA test data and predicts whether a student will perform at a **Low**, **Medium**, or **High** level based on:
- **Test Scores**: Math, Data Interpretation, Tech Computing, Verbal Reasoning, Logical Reasoning, General Reasoning
- **Behavior Data**: Test duration, tab switches, proctoring risk
- **Background**: Graduation details, work experience

## How It Works

1. **Input**: Student test scores and behavior data
2. **Processing**: ML model analyzes the data using Logistic Regression
3. **Output**: Performance prediction (Low/Medium/High) with confidence scores
4. **Dashboard**: Interactive web interface for predictions and analytics

## Project Structure

```
├── MBA_tests/                  # Data analysis and EDA
│   ├── MBA_tests_EDA.ipynb    # Jupyter notebook with analysis
│   ├── MBA_Tests_cleaned.csv  # Cleaned dataset
│   ├── MBA_Tests_EDA_Report_Detailed.pdf # EDA report
│   └── Graphs/                # Visualization outputs
├── data/                       # Training and test data
│   └── processed/
│       └── MBA_Tests_step2_ready.csv # Model-ready dataset
├── models/                     # Trained ML model
│   └── final_perf_bucket_model.pkl # Main prediction model
├── performance_marketing/      # Secondary ML model
│   └── performance_marketing_roi_classifier_balanced.joblib
├── app/                        # FastAPI backend
│   ├── main.py                # Main API application
│   └── startup.py             # Legacy startup script
├── dashboard/                  # Streamlit web interface
│   └── app_v2.py              # Dashboard application
├── docs/                       # Documentation and reports
├── performance_marketing/      # Secondary ML model
├── Dockerfile                  # Container configuration
├── docker-compose.yml          # Multi-service deployment
└── start.py                    # Production startup script
```

## Prerequisites

Before running the system, ensure you have:

- **Python 3.9+** installed
- **Required packages** installed: `pip install -r requirements.txt`
- **Model files** present in the `models/` directory
- **Ports 8000 and 8501** available on your system

## Quick Start

### Option 1: One-Command Startup (Recommended)
```bash
python start.py
```
This will start both the API and dashboard automatically.

### Option 2: Manual Startup

#### 1. Start the Backend API
```bash
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

#### 2. Start the Dashboard
```bash
python -m streamlit run dashboard/app_v2.py --server.port 8501 --server.address 0.0.0.0
```

### Option 3: Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up --build

# Or run individual services
docker-compose up backend frontend
```

### Access the System
- **Dashboard**: http://localhost:8501 (Login: `admin` / `admin123`)
- **API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## How to Use

### Option 1: Web Dashboard (Recommended)
1. Open http://localhost:8501
2. Login with `admin` / `admin123`
3. Go to **Individual Prediction**
4. Enter test scores and click **Predict**
5. View results and explanations

### Option 2: API Direct
1. Open http://localhost:8000/docs
2. Use the `/predict` endpoint
3. Send JSON data with test scores
4. Get prediction results

### Option 3: Batch Processing
1. Use the **Batch Prediction** section in dashboard
2. Upload CSV file with multiple students
3. Get predictions for all students at once

## Sample Input Data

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

## Understanding Results

### **Score Ranges (Business Logic Rules):**
- **Very Low Performance**: Scores below 40 across most sections
- **Low Performance**: Scores 40-59 across most sections  
- **Medium Performance**: Scores 60-79 across most sections
- **High Performance**: Scores 80+ across most sections

### **What You Get:**
- **Confidence scores** for each prediction
- **Top features** that influenced the decision
- **Probability breakdown** for all performance levels
- **Business logic explanation** for why the prediction was made
- **Logical predictions** that match your expectations

## Technical Details

- **Model**: Logistic Regression with 93.5% accuracy
- **Features**: 17 normalized features from test scores and behavior
- **Backend**: FastAPI (Python)
- **Frontend**: Streamlit
- **Data**: MBA test results from IIT Jodhpur
- **Data Analysis**: Complete EDA with 15+ visualizations in MBA_tests folder
- **Model Performance**: 93.5% accuracy, 99.7% ROC-AUC, 93.4% F1-Score

## Testing

Test the system with different inputs by using the dashboard or API directly:

### Using the Dashboard:
1. Go to http://localhost:8501
2. Login with `admin` / `admin123`
3. Use the Individual Prediction page to test different score combinations

### Using the API:
```bash
# Test API health
curl http://localhost:8000/health

# Test prediction endpoint
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d "{\"math_foundation_score\": 85.0, \"data_interpretation_score\": 78.0, \"tech_computing_score\": 82.0, \"verbal_reasoning_score\": 88.0, \"logical_reasoning_score\": 80.0, \"general_reasoning_score\": 83.0, \"test_duration_minutes\": 60.0, \"tab_switch_count\": 2, \"proctoring_risk_score\": 0.1}"
```

This will show you how predictions change based on different score combinations.

## Troubleshooting

### Common Issues:
1. **Port already in use**: 
   - Check what's using the port: `Get-NetTCPConnection -LocalPort 8000`
   - Kill the process: `taskkill /PID <PID> /F`
   - Or use a different port: `--port 8001`
2. **Model not loading**: Check if `models/final_perf_bucket_model.pkl` exists
3. **Dashboard not loading**: Ensure Streamlit is installed (`pip install streamlit`)
4. **Dashboard always shows Medium**: This was fixed - dashboard now calls real API
5. **Predictions seem illogical**: The improved API now provides logical predictions with business logic rules

### Testing the System:
```bash
# Test API health
curl http://localhost:8000/health

# Test prediction endpoint
curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d "{\"math_foundation_score\": 85.0, \"data_interpretation_score\": 78.0, \"tech_computing_score\": 82.0, \"verbal_reasoning_score\": 88.0, \"logical_reasoning_score\": 80.0, \"general_reasoning_score\": 83.0, \"test_duration_minutes\": 60.0, \"tab_switch_count\": 2, \"proctoring_risk_score\": 0.1}"
```

### Alternative Testing Methods:
- Use the web dashboard at http://localhost:8501 for interactive testing
- Use the API documentation at http://localhost:8000/docs for testing endpoints

### If API fails:
- Check if backend is running on port 8000
- Verify model file exists
- Check console for error messages

## What's Working

- **Dashboard**: Fully functional with login and all features
- **API**: Working with varied predictions based on input
- **Core Model**: 93.5% accuracy on test data
- **Predictions**: Vary correctly based on input scores  

## Data Analysis

The project includes comprehensive data analysis work in the `MBA_tests/` folder:

- **EDA Notebook**: `MBA_tests_EDA.ipynb` - Complete exploratory data analysis
- **Visualizations**: 15+ graphs analyzing score distributions, correlations, and patterns
- **Data Cleaning**: Outlier removal, missing value handling, standardization
- **EDA Report**: `MBA_Tests_EDA_Report_Detailed.pdf` - Detailed analysis report
- **Datasets**: Cleaned and processed datasets for model training

## Use Cases

- **Admissions**: Predict student performance before enrollment
- **Counseling**: Identify students needing additional support
- **Research**: Analyze factors affecting MBA performance
- **Training**: Understand which skills need improvement

## Future Enhancements

- Real-time model retraining
- More detailed feature explanations
- Integration with learning management systems
- Mobile app version

---

The system is production-ready and fully operational.

Start with the dashboard for the easiest experience, or use the API for programmatic access.
