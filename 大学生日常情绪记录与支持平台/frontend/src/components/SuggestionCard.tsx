import React from 'react'
import { Suggestion } from '../types'

interface SuggestionCardProps {
  suggestion: Suggestion
  onAction?: () => void
}

const getSuggestionIcon = (type: string): string => {
  const iconMap: Record<string, string> = {
    'immediate': '⚡',
    'short_term': '🎯',
    'long_term': '🌱',
    'resource': '📚'
  }
  return iconMap[type] || '💡'
}

const getSuggestionColor = (type: string): string => {
  const colorMap: Record<string, string> = {
    'immediate': '#fbbf24',
    'short_term': '#34d399',
    'long_term': '#60a5fa',
    'resource': '#a78bfa'
  }
  return colorMap[type] || '#667eea'
}

const getSuggestionLabel = (type: string): string => {
  const labelMap: Record<string, string> = {
    'immediate': '立即行动',
    'short_term': '短期目标',
    'long_term': '长期建议',
    'resource': '资源推荐'
  }
  return labelMap[type] || '建议'
}

const SuggestionCard: React.FC<SuggestionCardProps> = ({ suggestion, onAction }) => {
  const icon = getSuggestionIcon(suggestion.type)
  const color = getSuggestionColor(suggestion.type)
  const label = getSuggestionLabel(suggestion.type)

  return (
    <div
      style={{
        background: 'white',
        borderRadius: '12px',
        padding: '16px',
        marginBottom: '12px',
        boxShadow: '0 2px 8px rgba(0,0,0,0.08)',
        borderLeft: `4px solid ${color}`,
        transition: 'transform 0.2s'
      }}
    >
      <div style={{ display: 'flex', alignItems: 'center', gap: '8px', marginBottom: '8px' }}>
        <span style={{ fontSize: '24px' }}>{icon}</span>
        <div style={{ flex: 1 }}>
          <div style={{ fontWeight: 'bold', color: '#333' }}>{suggestion.title}</div>
          <div style={{ fontSize: '12px', color: color }}>{label}</div>
        </div>
      </div>
      
      <p style={{ color: '#666', lineHeight: '1.6', marginBottom: suggestion.actionable ? '12px' : '0' }}>
        {suggestion.description}
      </p>

      {suggestion.actionable && onAction && (
        <button
          onClick={onAction}
          style={{
            background: color,
            color: 'white',
            border: 'none',
            padding: '8px 16px',
            borderRadius: '6px',
            cursor: 'pointer',
            fontSize: '14px',
            width: '100%'
          }}
        >
          立即尝试
        </button>
      )}
    </div>
  )
}

export default SuggestionCard
