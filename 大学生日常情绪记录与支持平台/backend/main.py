from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import redis.asyncio as redis
from datetime import datetime

from agents.main_controller import MainControllerAgent
from database.connection import init_db, get_db
from database.redis_client import get_redis_client, init_redis
from models import User, EmotionRecord, AnalysisResult, UserProfile
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

app = FastAPI(
    title="大学生情绪支持平台 API",
    description="多Agent协作的智能情绪支持系统",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EmotionRecordRequest(BaseModel):
    user_id: int
    content: str
    related_events: Optional[List[str]] = []

class EmotionRecordResponse(BaseModel):
    success: bool
    emotion_analysis: Dict[str, Any]
    text_analysis: Dict[str, Any]
    stress_analysis: Dict[str, Any]
    suggestions: List[Dict[str, Any]]
    response: Dict[str, Any]

@app.on_event("startup")
async def startup_event():
    await init_db()
    await init_redis()

@app.get("/")
async def root():
    return {
        "message": "大学生情绪支持平台 API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.post("/api/emotion/record", response_model=EmotionRecordResponse)
async def record_emotion(
    request: EmotionRecordRequest,
    db: AsyncSession = Depends(get_db)
):
    try:
        redis_client = get_redis_client()
        controller = MainControllerAgent(redis_client)
        
        result = await controller.process_user_input(
            user_id=request.user_id,
            user_input=request.content
        )
        
        if not result.get("success"):
            raise HTTPException(status_code=500, detail=result.get("error"))
        
        emotion_record = EmotionRecord(
            user_id=request.user_id,
            raw_text=request.content,
            emotion_type=result["emotion_analysis"].get("primary_emotion", "unknown"),
            emotion_intensity=result["emotion_analysis"].get("emotion_intensity", 5),
            related_events={"events": request.related_events},
            context_summary=result["response"].get("message", "")
        )
        db.add(emotion_record)
        await db.commit()
        await db.refresh(emotion_record)
        
        analysis_result = AnalysisResult(
            record_id=emotion_record.id,
            user_id=request.user_id,
            stress_sources=result["stress_analysis"],
            trigger_factors=request.related_events,
            pattern_detected="",
            suggested_actions=result["suggestions"],
            confidence_score=0.8
        )
        db.add(analysis_result)
        await db.commit()
        
        return EmotionRecordResponse(
            success=True,
            emotion_analysis=result["emotion_analysis"],
            text_analysis=result["text_analysis"],
            stress_analysis=result["stress_analysis"],
            suggestions=result["suggestions"],
            response=result["response"]
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/emotion/analysis")
async def get_emotion_analysis(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    try:
        result = await db.execute(
            select(EmotionRecord)
            .where(EmotionRecord.user_id == user_id)
            .order_by(EmotionRecord.record_time.desc())
            .limit(30)
        )
        records = result.scalars().all()
        
        if not records:
            return {
                "success": True,
                "data": {
                    "emotion_trends": [],
                    "stress_distribution": {},
                    "summary": "暂无数据"
                }
            }
        
        emotion_data = []
        for record in records:
            emotion_data.append({
                "date": record.record_time.isoformat() if hasattr(record.record_time, 'isoformat') else str(record.record_time),
                "intensity": record.emotion_intensity,
                "emotion": record.emotion_type
            })
        
        return {
            "success": True,
            "data": {
                "emotion_trends": emotion_data,
                "stress_distribution": {},
                "summary": f"共 {len(records)} 条记录"
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/emotion/history")
async def get_emotion_history(
    user_id: int,
    limit: int = 50,
    db: AsyncSession = Depends(get_db)
):
    try:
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
                    "time": record.record_time.isoformat() if hasattr(record.record_time, 'isoformat') else str(record.record_time)
                }
                for record in records
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/user/settings")
async def update_user_settings(
    user_id: int,
    settings: Dict[str, Any],
    db: AsyncSession = Depends(get_db)
):
    try:
        result = await db.execute(
            select(UserProfile).where(UserProfile.user_id == user_id)
        )
        profile = result.scalar_one_or_none()
        
        if not profile:
            profile = UserProfile(user_id=user_id)
            db.add(profile)
        
        if "reminder_enabled" in settings:
            pass
        if "privacy_mode" in settings:
            pass
        
        await db.commit()
        
        return {"success": True, "message": "设置已更新"}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/user/settings")
async def get_user_settings(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    try:
        result = await db.execute(
            select(UserProfile).where(UserProfile.user_id == user_id)
        )
        profile = result.scalar_one_or_none()
        
        if not profile:
            return {
                "success": True,
                "data": {
                    "reminder_enabled": True,
                    "reminder_time": "21:00",
                    "privacy_mode": False
                }
            }
        
        return {
            "success": True,
            "data": {
                "reminder_enabled": True,
                "reminder_time": "21:00",
                "privacy_mode": False
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/user/profile")
async def get_user_profile(
    user_id: int,
    db: AsyncSession = Depends(get_db)
):
    try:
        result = await db.execute(
            select(User).where(User.id == user_id)
        )
        user = result.scalar_one_or_none()
        
        if not user:
            raise HTTPException(status_code=404, detail="用户不存在")
        
        return {
            "success": True,
            "data": {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "created_at": user.created_at.isoformat() if hasattr(user.created_at, 'isoformat') else str(user.created_at)
            }
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
