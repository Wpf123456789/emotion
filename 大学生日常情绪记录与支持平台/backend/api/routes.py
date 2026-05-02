from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from pydantic import BaseModel
from datetime import datetime

from database.connection import get_db
from models import User, EmotionRecord, AnalysisResult, UserProfile

router = APIRouter(prefix="/api", tags=["API"])

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

@router.post("/users/", response_model=UserResponse)
async def create_user(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    user = User(
        username=user_data.username,
        email=user_data.email,
        password_hash=user_data.password
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user

@router.get("/users/{user_id}/records")
async def get_user_records(
    user_id: int,
    limit: int = 50,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(EmotionRecord)
        .where(EmotionRecord.user_id == user_id)
        .order_by(EmotionRecord.record_time.desc())
        .limit(limit)
    )
    records = result.scalars().all()
    
    return {
        "success": True,
        "data": [
            {
                "id": record.id,
                "content": record.raw_text,
                "emotion": record.emotion_type,
                "intensity": record.emotion_intensity,
                "time": record.record_time.isoformat() if hasattr(record.record_time, 'isoformat') else str(record.record_time),
                "related_events": record.related_events
            }
            for record in records
        ]
    }

@router.get("/stats/summary")
async def get_stats_summary(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(EmotionRecord)
        .where(EmotionRecord.user_id == user_id)
    )
    records = result.scalars().all()
    
    if not records:
        return {
            "success": True,
            "data": {
                "total_records": 0,
                "average_intensity": 0,
                "most_common_emotion": "暂无数据",
                "current_streak": 0
            }
        }
    
    emotion_counts = {}
    total_intensity = 0
    
    for record in records:
        emotion_counts[record.emotion_type] = emotion_counts.get(record.emotion_type, 0) + 1
        total_intensity += record.emotion_intensity
    
    most_common = max(emotion_counts.items(), key=lambda x: x[1])[0] if emotion_counts else "未知"
    avg_intensity = total_intensity / len(records) if records else 0
    
    return {
        "success": True,
        "data": {
            "total_records": len(records),
            "average_intensity": round(avg_intensity, 1),
            "most_common_emotion": most_common,
            "current_streak": len(records)
        }
    }
