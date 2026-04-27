# app/routes/meals.py
from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.schemas import MealLogRequest, MealResponse
from app.services import db_service, gemini_service
from datetime import datetime

router = APIRouter(prefix="/meals", tags=["meals"])

@router.post("/log-meal", response_model=MealResponse)
async def log_meal(request: MealLogRequest):
    if not request.meal_text.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, 
            detail="Meal text cannot be empty"
        )
    
    try:
        # 1. Analyze with Gemini
        analysis = await gemini_service.analyze_meal(request.meal_text)
        
        # Verify all keys are present
        required_keys = {"calories_estimate", "protein_g", "carbs_g", "fat_g", "health_score", "tip"}
        if not required_keys.issubset(analysis.keys()):
            raise ValueError(f"Missing keys in analysis response. Required: {required_keys}, Got: {list(analysis.keys())}")
            
        # 2. Save to DB
        meal_id = await db_service.log_meal(request.meal_text, analysis)
        
        # 3. Return Response
        return MealResponse(
            id=meal_id,
            timestamp=datetime.now(),
            meal_text=request.meal_text,
            analysis=analysis
        )
    except ValueError as ve:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(ve)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while logging the meal: {str(e)}"
        )

@router.get("/today", response_model=List[MealResponse])
async def get_meals_today():
    try:
        meals = await db_service.get_meals_today()
        # Ensure timestamp behaves nicely with Pydantic MealResponse
        return meals
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to retrieve today's meals: {str(e)}"
        )
