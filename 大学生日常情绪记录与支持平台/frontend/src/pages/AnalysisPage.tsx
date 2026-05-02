import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts'

interface EmotionData {
  date: string
  intensity: number
  emotion: string
}

interface StressData {
  name: string
  value: number
}

const COLORS = ['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe', '#00f2fe']

const AnalysisPage: React.FC = () => {
  const [emotionData, setEmotionData] = useState<EmotionData[]>([])
  const [stressData, setStressData] = useState<StressData[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadAnalysisData()
  }, [])

  const loadAnalysisData = async () => {
    try {
      const response = await axios.get('/api/emotion/analysis', {
        params: { user_id: 1 }
      })
      
      const mockEmotionData: EmotionData[] = [
        { date: '周一', intensity: 6, emotion: '焦虑' },
        { date: '周二', intensity: 5, emotion: '平静' },
        { date: '周三', intensity: 7, emotion: '压力' },
        { date: '周四', intensity: 4, emotion: '好转' },
        { date: '周五', intensity: 5, emotion: '期待' },
        { date: '周六', intensity: 3, emotion: '放松' },
        { date: '周日', intensity: 4, emotion: '平静' },
      ]
      setEmotionData(mockEmotionData)

      const mockStressData: StressData[] = [
        { name: '学业压力', value: 35 },
        { name: '人际关系', value: 25 },
        { name: '未来焦虑', value: 20 },
        { name: '自我评价', value: 15 },
        { name: '其他', value: 5 },
      ]
      setStressData(mockStressData)
      
    } catch (error) {
      console.error('加载分析数据失败:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="container">加载中...</div>
  }

  return (
    <div className="analysis-page">
      <div className="container">
        <h1>📊 情绪分析</h1>
        <p style={{ color: '#666', marginBottom: '24px' }}>
          通过长期记录和分析，了解你的情绪模式和压力来源
        </p>

        <div style={{ marginBottom: '32px' }}>
          <h2>情绪强度趋势</h2>
          <div style={{ height: '300px', marginTop: '16px' }}>
            <ResponsiveContainer width="100%" height="100%">
              <LineChart data={emotionData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="date" />
                <YAxis domain={[0, 10]} />
                <Tooltip />
                <Legend />
                <Line type="monotone" dataKey="intensity" stroke="#667eea" strokeWidth={2} />
              </LineChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div style={{ marginBottom: '32px' }}>
          <h2>压力来源分布</h2>
          <div style={{ height: '300px', marginTop: '16px' }}>
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={stressData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                  outerRadius={100}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {stressData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div style={{ 
          padding: '20px', 
          background: '#f8f9fa', 
          borderRadius: '8px',
          borderLeft: '4px solid #667eea'
        }}>
          <h3>💡 个性化洞察</h3>
          <ul style={{ color: '#666', lineHeight: '2', marginTop: '12px' }}>
            <li>你的学业压力在本周有所波动，建议适当调整学习节奏</li>
            <li>周末的情绪状态明显好于工作日，注意保持</li>
            <li>人际关系方面的压力值得关注，可以尝试主动沟通</li>
          </ul>
        </div>
      </div>
    </div>
  )
}

export default AnalysisPage
