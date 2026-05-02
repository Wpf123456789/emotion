from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class EmotionRecord(Base):
    __tablename__ = "emotion_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    record_time = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    raw_text = Column(Text, nullable=False)
    emotion_type = Column(String(50), nullable=False)
    emotion_intensity = Column(Integer, nullable=False)
    related_events = Column(JSON, default=dict)
    context_summary = Column(Text)

    def __repr__(self):
        return f"<EmotionRecord(id={self.id}, user_id={self.user_id}, emotion_type={self.emotion_type})>"
