# app/models/schemas.py
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class MealLogRequest(BaseModel):
    meal_text: str = Field(..., max_length=500, description="The text description of the meal")

class MealAnalysis(BaseModel):
    calories_estimate: int
    protein_g: int
    carbs_g: int
    fat_g: int
    health_score: int = Field(..., ge=1, le=10)
    tip: str

class MealResponse(BaseModel):
    id: int
    timestamp: datetime
    meal_text: str
    analysis: MealAnalysis

class SwapRequest(BaseModel):
    food_item: str = Field(..., max_length=100, description="The food item to swap")

class SwapItem(BaseModel):
    food: str
    reason: str

class SwapResponse(BaseModel):
    swaps: List[SwapItem]

class DailyTipResponse(BaseModel):
    pattern: str
    suggestion: str

class ContextRequest(BaseModel):
    context_text: str = Field(..., max_length=500)
