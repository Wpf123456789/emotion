import React from 'react'
import { EmotionAnalysis } from '../types'

interface EmotionTagProps {
  emotion: string
  intensity: number
  size?: 'small' | 'medium' | 'large'
}

const getEmotionEmoji = (emotion: string): string => {
  const emotionMap: Record<string, string> = {
    '喜悦': '😊',
    '平静': '😌',
    '焦虑': '😰',
    '悲伤': '😢',
    '愤怒': '😠',
    '恐惧': '😨',
    '惊讶': '😮',
    '压力': '😓',
    '期待': '🤩',
    '放松': '😴',
    'unknown': '😐'
  }
  return emotionMap[emotion] || '😐'
}

const getEmotionColor = (emotion: string): string => {
  const colorMap: Record<string, string> = {
    '喜悦': '#4ade80',
    '平静': '#60a5fa',
    '焦虑': '#fbbf24',
    '悲伤': '#818cf8',
    '愤怒': '#f87171',
    '恐惧': '#a78bfa',
    '惊讶': '#fb923c',
    '压力': '#f472b6',
    '期待': '#34d399',
    '放松': '#22d3ee',
    'unknown': '#9ca3af'
  }
  return colorMap[emotion] || '#9ca3af'
}

const EmotionTag: React.FC<EmotionTagProps> = ({ emotion, intensity, size = 'medium' }) => {
  const emoji = getEmotionEmoji(emotion)
  const color = getEmotionColor(emotion)
  
  const sizeStyles = {
    small: { fontSize: '12px', padding: '4px 8px' },
    medium: { fontSize: '14px', padding: '8px 12px' },
    large: { fontSize: '16px', padding: '12px 16px' }
  }

  return (
    <div
      style={{
        display: 'inline-flex',
        alignItems: 'center',
        gap: '6px',
        background: `${color}20`,
        color: color,
        borderRadius: '20px',
        fontWeight: '500',
        ...sizeStyles[size]
      }}
    >
      <span>{emoji}</span>
      <span>{emotion}</span>
      <span style={{ fontSize: '12px', opacity: 0.8 }}>
        {intensity}/10
      </span>
    </div>
  )
}

export default EmotionTag
