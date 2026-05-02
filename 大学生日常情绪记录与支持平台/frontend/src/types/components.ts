import { EmotionRecord, EmotionAnalysis, StressAnalysis, Suggestion } from '../types'

export interface HomePageProps {}

export interface RecordPageProps {}

export interface AnalysisPageProps {}

export interface ProfilePageProps {}

export interface EmotionChartData {
  date: string
  intensity: number
  emotion: string
}

export interface StressChartData {
  name: string
  value: number
}

export interface EmotionState {
  records: EmotionRecord[]
  currentEmotion: EmotionAnalysis | null
  currentStress: StressAnalysis | null
  suggestions: Suggestion[]
  loading: boolean
  error: string | null
}

export interface EmotionAction {
  type: 'SET_RECORDS' | 'SET_CURRENT_EMOTION' | 'SET_CURRENT_STRESS' | 'SET_SUGGESTIONS' | 'SET_LOADING' | 'SET_ERROR' | 'RESET'
  payload?: any
}
