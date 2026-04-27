# app/routes/suggestions.py
from fastapi import APIRouter, HTTPException, status, Path
from app.models.schemas import SwapResponse, DailyTipResponse
from app.services import db_service, gemini_service
import json

router = APIRouter(prefix="/suggestions", tags=["suggestions"])

@router.get("/daily-tip", response_model=DailyTipResponse)
async def get_daily_tip():
    try:
        meals = await db_service.get_meals_today()
        if len(meals) < 3:
            return DailyTipResponse(
                pattern="Not enough data",
                suggestion="Please log at least 3 meals today to get personalized daily tips."
            )
        
        # Prepare meal list for Gemini
        meal_list = ", ".join([m["meal_text"] for m in meals])
        
        analysis = await gemini_service.analyze_daily_pattern(meal_list)
        return DailyTipResponse(**analysis)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate daily tip: {str(e)}"
        )

@router.get("/swap/{food}", response_model=SwapResponse)
async def get_healthy_swap(food: str = Path(..., min_length=1, max_length=100)):
    try:
        swap_data = await gemini_service.suggest_healthy_swap(food)
        return SwapResponse(**swap_data)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate swap suggestions: {str(e)}"
        )
