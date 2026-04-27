# app/services/db_service.py
import aiosqlite
import json
from typing import List, Dict, Any

DATABASE_URL = "nutrisense.db"

async def init_db():
    async with aiosqlite.connect(DATABASE_URL) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS meals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                meal_text TEXT NOT NULL,
                analysis_json TEXT NOT NULL
            )
        """)
        await db.commit()

async def log_meal(meal_text: str, analysis: Dict[str, Any]) -> int:
    async with aiosqlite.connect(DATABASE_URL) as db:
        cursor = await db.execute(
            "INSERT INTO meals (meal_text, analysis_json) VALUES (?, ?)",
            (meal_text, json.dumps(analysis))
        )
        await db.commit()
        return cursor.lastrowid

async def get_meals_today() -> List[Dict[str, Any]]:
    # Simple SQLite implementation for today's meals
    # Since sqlite doesn't have robust timezone support out of box, using date('now', 'localtime')
    async with aiosqlite.connect(DATABASE_URL) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM meals WHERE date(timestamp) = date('now', 'localtime')"
        )
        rows = await cursor.fetchall()
        result = []
        for row in rows:
            record = dict(row)
            record["analysis"] = json.loads(record["analysis_json"])
            result.append(record)
        return result

async def get_recent_meals(days: int = 7) -> List[Dict[str, Any]]:
    async with aiosqlite.connect(DATABASE_URL) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM meals WHERE timestamp >= date('now', 'localtime', ?)", (f'-{days} days',)
        )
        rows = await cursor.fetchall()
        result = []
        for row in rows:
            record = dict(row)
            record["analysis"] = json.loads(record["analysis_json"])
            result.append(record)
        return result
