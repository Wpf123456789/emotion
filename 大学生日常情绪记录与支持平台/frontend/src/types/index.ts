export interface EmotionRecord {
  id: number
  content: string
  emotion: string
  intensity: number
  time: string
  relatedEvents?: string[]
}

export interface EmotionAnalysis {
  primary_emotion: string
  emotion_intensity: number
  mixed_emotions: string[]
  sentiment: 'positive' | 'negative' | 'neutral'
}

export interface TextAnalysis {
  key_events: string[]
  related_persons: string[]
  time_mentions: string
  self_evaluation_pattern: string
  implicit_stress_signals: string[]
}

export interface StressAnalysis {
  primary_stress: string
  secondary_stress: string[]
  stress_level: number
  trigger_events: string[]
  affected_areas: string[]
}

export interface Suggestion {
  type: 'immediate' | 'short_term' | 'long_term' | 'resource'
  title: string
  description: string
  actionable: boolean
}

export interface UserProfile {
  id: number
  username: string
  email: string
  created_at: string
  preferences?: Record<string, any>
}

export interface UserSettings {
  reminder_enabled: boolean
  reminder_time: string
  privacy_mode: boolean
}

export interface EmotionTrend {
  date: string
  intensity: number
  emotion: string
}

export interface StressDistribution {
  name: string
  value: number
}

export interface ApiResponse<T> {
  success: boolean
  data?: T
  error?: string
  message?: string
}

export interface RecordEmotionRequest {
  user_id: number
  content: string
  related_events?: string[]
}

export interface AnalysisResponse {
  success: boolean
  emotion_analysis: EmotionAnalysis
  text_analysis: TextAnalysis
  stress_analysis: StressAnalysis
  suggestions: Suggestion[]
  response: {
    message: string
    emotion_state: string
    stress_level: number
  }
}
