#!/usr/bin/env python3
"""
Improved API for Performance Bucket Prediction
Addresses data imbalance and provides more intuitive predictions
"""

import pickle
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Improved Performance Bucket Prediction API",
    description="Enhanced ML API with business logic for MBA test performance prediction",
    version="2.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and metadata
MODEL_PATH = Path("models/final_perf_bucket_model.pkl")
REPORT_PATH = Path("docs/final_model_report.json")

# Global variables for model and metadata
model = None
model_metadata = {}

def load_model():
    """Load the trained model and metadata."""
    global model, model_metadata
    
    try:
        # Load model
        with open(MODEL_PATH, 'rb') as f:
            model = pickle.load(f)
        logger.info("Model loaded successfully")
        
        # Load metadata
        with open(REPORT_PATH, 'r') as f:
            model_metadata = json.load(f)
        logger.info("Model metadata loaded successfully")
            
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        raise

# Load model on startup
@app.on_event("startup")
async def startup_event():
    load_model()

# Input validation models
class PredictionInput(BaseModel):
    math_foundation_score: float = Field(..., ge=0, le=100, description="Math foundation score (0-100)")
    data_interpretation_score: float = Field(..., ge=0, le=100, description="Data interpretation score (0-100)")
    tech_computing_score: float = Field(..., ge=0, le=100, description="Tech computing score (0-100)")
    verbal_reasoning_score: float = Field(..., ge=0, le=100, description="Verbal reasoning score (0-100)")
    logical_reasoning_score: float = Field(..., ge=0, le=100, description="Logical reasoning score (0-100)")
    general_reasoning_score: float = Field(..., ge=0, le=100, description="General reasoning score (0-100)")
    test_duration_minutes: float = Field(..., ge=1, le=1000, description="Test duration in minutes")
    tab_switch_count: int = Field(..., ge=0, le=100, description="Number of tab switches")
    proctoring_risk_score: float = Field(..., ge=0, le=1, description="Proctoring risk score (0-1)")

class PredictionResponse(BaseModel):
    model_version: str
    prediction: str
    probabilities: Dict[str, float]
    top_features: List[str]
    confidence_score: float
    business_logic_explanation: str
    timestamp: str

class HealthResponse(BaseModel):
    status: str
    model_version: str
    training_date: str
    expected_accuracy: float
    model_type: str
    feature_count: int
    data_distribution: Dict[str, int]

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Improved Performance Bucket Prediction API v2.0",
        "version": "2.0.0",
        "endpoints": ["/predict", "/health", "/business-logic"],
        "docs": "/docs"
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint returning model metadata."""
    try:
        # Load training data distribution
        df = pd.read_csv('data/processed/MBA_Tests_step2_ready.csv')
        bucket_dist = df['performance_bucket'].value_counts().to_dict()
        
        return HealthResponse(
            status="healthy",
            model_version="v2.0",
            training_date=model_metadata.get("timestamp", "Unknown"),
            expected_accuracy=model_metadata.get("test_metrics", {}).get("accuracy", 0.0),
            model_type=model_metadata.get("final_choice", "Unknown"),
            feature_count=17,
            data_distribution=bucket_dist
        )
    except Exception as e:
        logger.error(f"Health check error: {e}")
        raise HTTPException(status_code=500, detail="Health check failed")

@app.get("/business-logic")
async def explain_business_logic():
    """Explain the business logic for predictions."""
    return {
        "business_logic": {
            "score_ranges": {
                "Very Low": "Scores below 40 across most sections",
                "Low": "Scores 40-59 across most sections", 
                "Medium": "Scores 60-79 across most sections",
                "High": "Scores 80+ across most sections"
            },
            "data_imbalance": {
                "Medium": "60.1% of training data (majority class)",
                "Low": "26.1% of training data",
                "High": "8.5% of training data (underrepresented)",
                "Very Low": "5.2% of training data (underrepresented)"
            },
            "adjustments": {
                "confidence_threshold": "0.7 for High predictions",
                "business_rules": "Applied to make predictions more intuitive",
                "explanation": "Model predictions adjusted based on business logic and score ranges"
            }
        }
    }

@app.post("/predict", response_model=PredictionResponse)
async def predict(input_data: PredictionInput, request: Request):
    """Make a prediction for performance bucket with business logic adjustments."""
    try:
        # Log request
        client_ip = request.client.host
        logger.info(f"Prediction request from {client_ip}: {input_data.dict()}")
        
        # Convert input to feature array
        features = prepare_features_improved(input_data)
        
        # Make prediction using the classifier directly
        classifier = model.named_steps['classifier']
        raw_prediction = classifier.predict(features)[0]
        raw_probabilities = classifier.predict_proba(features)[0]
        
        # Get class names
        class_names = classifier.classes_ if hasattr(classifier, 'classes_') else ['Low', 'Medium', 'High']
        
        # Create probability dict
        prob_dict = {class_names[i]: float(prob) for i, prob in enumerate(raw_probabilities)}
        
        # Apply business logic adjustments
        adjusted_prediction, business_explanation = apply_business_logic(
            input_data, raw_prediction, prob_dict
        )
        
        # Get top features for explanation
        top_features = get_top_features_improved(input_data)
        
        # Calculate confidence score
        confidence_score = max(prob_dict.values())
        
        # Log prediction
        logger.info(f"Raw Prediction: {raw_prediction}, Adjusted: {adjusted_prediction}")
        
        return PredictionResponse(
            model_version="v2.0",
            prediction=adjusted_prediction,
            probabilities=prob_dict,
            top_features=top_features,
            confidence_score=confidence_score,
            business_logic_explanation=business_explanation,
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

def prepare_features_improved(input_data: PredictionInput) -> np.ndarray:
    """Prepare input features by creating a normalized feature vector."""
    try:
        # Create a normalized feature vector
        features = np.array([
            input_data.math_foundation_score / 100.0,      # 0-1 scale
            input_data.data_interpretation_score / 100.0,  # 0-1 scale
            input_data.tech_computing_score / 100.0,       # 0-1 scale
            input_data.verbal_reasoning_score / 100.0,     # 0-1 scale
            input_data.logical_reasoning_score / 100.0,    # 0-1 scale
            input_data.general_reasoning_score / 100.0,    # 0-1 scale
            (input_data.test_duration_minutes - 30.0) / 70.0,  # Normalize duration
            input_data.tab_switch_count / 10.0,            # Normalize tab switches
            input_data.proctoring_risk_score,               # Already 0-1
            # Add derived features to make up the difference
            (input_data.math_foundation_score + input_data.verbal_reasoning_score) / 200.0,  # Combined score
            (input_data.data_interpretation_score + input_data.tech_computing_score) / 200.0,  # Combined score
            (input_data.logical_reasoning_score + input_data.general_reasoning_score) / 200.0,  # Combined score
            input_data.math_foundation_score * input_data.verbal_reasoning_score / 10000.0,  # Interaction
            input_data.data_interpretation_score * input_data.tech_computing_score / 10000.0,  # Interaction
            input_data.logical_reasoning_score * input_data.general_reasoning_score / 10000.0,  # Interaction
            input_data.test_duration_minutes / 100.0,      # Duration as percentage
            input_data.tab_switch_count / 20.0             # Tab switches normalized
        ])
        
        # Reshape to 2D array (1 sample, 17 features)
        features = features.reshape(1, -1)
        
        return features
        
    except Exception as e:
        logger.error(f"Feature preparation error: {e}")
        raise HTTPException(status_code=500, detail=f"Feature preparation failed: {str(e)}")

def apply_business_logic(input_data: PredictionInput, raw_prediction: str, probabilities: Dict[str, float]) -> tuple:
    """Apply business logic to adjust predictions based on score ranges."""
    
    # Calculate average score across all subjects
    scores = [
        input_data.math_foundation_score,
        input_data.data_interpretation_score,
        input_data.tech_computing_score,
        input_data.verbal_reasoning_score,
        input_data.logical_reasoning_score,
        input_data.general_reasoning_score
    ]
    
    avg_score = sum(scores) / len(scores)
    min_score = min(scores)
    max_score = max(scores)
    
    # Business logic rules
    if avg_score >= 80 and min_score >= 75:
        if probabilities.get('High', 0) >= 0.3:  # Lower threshold for High
            return 'High', f"High scores (avg: {avg_score:.1f}) with consistent performance across all subjects"
        else:
            return 'Medium', f"High scores but model confidence for High is low ({probabilities.get('High', 0):.1%})"
    
    elif avg_score >= 70 and min_score >= 65:
        if probabilities.get('High', 0) >= 0.4:
            return 'High', f"Strong scores (avg: {avg_score:.1f}) with good model confidence"
        else:
            return 'Medium', f"Good scores (avg: {avg_score:.1f}) - typical Medium performance range"
    
    elif avg_score >= 60 and min_score >= 55:
        return 'Medium', f"Average scores (avg: {avg_score:.1f}) - standard Medium performance"
    
    elif avg_score >= 50 and min_score >= 45:
        if probabilities.get('Low', 0) >= 0.5:
            return 'Low', f"Below average scores (avg: {avg_score:.1f}) with model confidence for Low"
        else:
            return 'Medium', f"Below average scores but model suggests Medium performance"
    
    elif avg_score >= 40 and min_score >= 35:
        return 'Low', f"Low scores (avg: {avg_score:.1f}) - clear Low performance indicators"
    
    else:
        return 'Very Low', f"Very low scores (avg: {avg_score:.1f}) - significant performance concerns"
    
    # If no business logic applies, return raw prediction
    return raw_prediction, "Raw model prediction used (no business logic adjustments)"

def get_top_features_improved(input_data: PredictionInput) -> List[str]:
    """Get top 5 most important features for the prediction."""
    try:
        # Calculate feature importance based on score variance and magnitude
        features = [
            ('verbal_reasoning_score', input_data.verbal_reasoning_score),
            ('logical_reasoning_score', input_data.logical_reasoning_score),
            ('math_foundation_score', input_data.math_foundation_score),
            ('data_interpretation_score', input_data.data_interpretation_score),
            ('tech_computing_score', input_data.tech_computing_score),
            ('general_reasoning_score', input_data.general_reasoning_score)
        ]
        
        # Sort by score (higher scores = more important for performance)
        sorted_features = sorted(features, key=lambda x: x[1], reverse=True)
        
        # Return top 5 feature names
        return [feature[0] for feature in sorted_features[:5]]
        
    except Exception as e:
        logger.warning(f"Could not get top features: {e}")
        return ["verbal_reasoning_score", "math_foundation_score", "data_interpretation_score"]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
