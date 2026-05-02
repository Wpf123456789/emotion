import json
import redis
from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta

class MemoryManager:
    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client
        self.short_term_prefix = "memory:short_term:"
        self.medium_term_prefix = "memory:medium_term:"
        self.long_term_prefix = "memory:long_term:"
        self.context_window = 10

    async def update_short_term(self, user_id: int, data: Dict[str, Any]) -> None:
        key = f"{self.short_term_prefix}{user_id}"
        serialized_data = json.dumps({
            "timestamp": datetime.now().isoformat(),
            "data": data
        })
        self.redis.lpush(key, serialized_data)
        self.redis.ltrim(key, 0, self.context_window - 1)

    async def get_short_term(self, user_id: int) -> List[Dict[str, Any]]:
        key = f"{self.short_term_prefix}{user_id}"
        items = self.redis.lrange(key, 0, -1)
        return [json.loads(item.decode() if isinstance(item, bytes) else item) for item in items]

    async def store_medium_term(self, user_id: int, summary: str) -> None:
        key = f"{self.medium_term_prefix}{user_id}"
        serialized_summary = json.dumps({
            "timestamp": datetime.now().isoformat(),
            "summary": summary
        })
        self.redis.lpush(key, serialized_summary)
        self.redis.ltrim(key, 0, 6)

    async def get_medium_term(self, user_id: int) -> List[Dict[str, Any]]:
        key = f"{self.medium_term_prefix}{user_id}"
        items = self.redis.lrange(key, 0, -1)
        return [json.loads(item.decode() if isinstance(item, bytes) else item) for item in items]

    async def update_long_term(self, user_id: int, insights: Dict[str, Any]) -> None:
        key = f"{self.long_term_prefix}{user_id}"
        existing = self.redis.get(key)
        if existing:
            existing_data = json.loads(existing.decode() if isinstance(existing, bytes) else existing)
            existing_data["insights"].append({
                "timestamp": datetime.now().isoformat(),
                "data": insights
            })
            if len(existing_data["insights"]) > 50:
                existing_data["insights"] = existing_data["insights"][-50:]
        else:
            existing_data = {"insights": [{
                "timestamp": datetime.now().isoformat(),
                "data": insights
            }]}
        self.redis.set(key, json.dumps(existing_data))

    async def get_long_term(self, user_id: int) -> Optional[Dict[str, Any]]:
        key = f"{self.long_term_prefix}{user_id}"
        data = self.redis.get(key)
        if data:
            return json.loads(data.decode() if isinstance(data, bytes) else data)
        return None

    async def should_generate_summary(self, user_id: int) -> bool:
        medium_term = await self.get_medium_term(user_id)
        if not medium_term:
            return True
        last_summary_time = datetime.fromisoformat(medium_term[0]["timestamp"])
        return datetime.now() - last_summary_time > timedelta(days=1)

    async def extract_key_insights(self, short_term_data: List[Dict], medium_term_data: List[Dict]) -> Dict[str, Any]:
        return {
            "emotion_patterns": [],
            "stress_triggers": [],
            "coping_strategies": [],
            "timestamp": datetime.now().isoformat()
        }
