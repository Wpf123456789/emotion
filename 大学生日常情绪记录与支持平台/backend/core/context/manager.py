from typing import List, Dict, Any
from datetime import datetime

class ContextManager:
    def __init__(self, max_history: int = 50):
        self.max_history = max_history
        self.contexts: Dict[int, List[Dict[str, Any]]] = {}

    def add_interaction(self, user_id: int, role: str, content: str, metadata: Dict[str, Any] = None) -> None:
        if user_id not in self.contexts:
            self.contexts[user_id] = []
        
        interaction = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        
        self.contexts[user_id].append(interaction)
        
        if len(self.contexts[user_id]) > self.max_history:
            self.contexts[user_id] = self.contexts[user_id][-self.max_history:]

    def get_context(self, user_id: int, limit: int = None) -> List[Dict[str, Any]]:
        if user_id not in self.contexts:
            return []
        
        if limit:
            return self.contexts[user_id][-limit:]
        return self.contexts[user_id]

    def get_conversation_string(self, user_id: int, limit: int = None) -> str:
        context = self.get_context(user_id, limit)
        if not context:
            return ""
        
        conversation = []
        for item in context:
            role = "用户" if item["role"] == "user" else "助手"
            conversation.append(f"{role}：{item['content']}")
        
        return "\n".join(conversation)

    def clear_context(self, user_id: int) -> None:
        if user_id in self.contexts:
            self.contexts[user_id] = []

    def get_last_interaction(self, user_id: int) -> Dict[str, Any]:
        if user_id in self.contexts and self.contexts[user_id]:
            return self.contexts[user_id][-1]
        return None

    def get_emotion_summary(self, user_id: int, limit: int = 10) -> str:
        recent = self.get_context(user_id, limit)
        emotions = [item["metadata"].get("emotion_type") for item in recent if item["metadata"].get("emotion_type")]
        if emotions:
            emotion_counts = {}
            for emotion in emotions:
                emotion_counts[emotion] = emotion_counts.get(emotion, 0) + 1
            return f"最近记录的情绪：{', '.join([f'{k}({v}次)' for k, v in emotion_counts.items()])}"
        return "暂无情绪记录"
