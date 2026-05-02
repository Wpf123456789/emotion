import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import axios from 'axios'
import toast from 'react-hot-toast'

const RecordPage: React.FC = () => {
  const navigate = useNavigate()
  const [content, setContent] = useState('')
  const [relatedEvents, setRelatedEvents] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async () => {
    if (!content.trim()) {
      toast.error('请输入你的心情记录')
      return
    }

    setLoading(true)
    try {
      const response = await axios.post('/api/emotion/record', {
        user_id: 1,
        content,
        related_events: relatedEvents.split(',').map(e => e.trim()).filter(e => e)
      })
      
      toast.success('记录成功！')
      navigate('/analysis')
    } catch (error) {
      console.error('提交失败:', error)
      toast.error('提交失败，请稍后重试')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="record-page">
      <div className="container">
        <h1>📝 详细记录</h1>
        <p style={{ color: '#666', marginBottom: '24px' }}>
          详细记录你的情绪、想法和发生的事情，帮助你更好地了解自己
        </p>

        <div style={{ marginBottom: '24px' }}>
          <label style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>
            今天发生了什么？
          </label>
          <textarea
            className="textarea"
            placeholder="详细描述你今天的经历、感受和想法..."
            value={content}
            onChange={(e) => setContent(e.target.value)}
          />
        </div>

        <div style={{ marginBottom: '24px' }}>
          <label style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>
            相关事件（可选，用逗号分隔）
          </label>
          <input
            type="text"
            className="textarea"
            placeholder="例如：考试、朋友矛盾、家庭问题..."
            value={relatedEvents}
            onChange={(e) => setRelatedEvents(e.target.value)}
            style={{ minHeight: '60px' }}
          />
        </div>

        <div style={{ display: 'flex', gap: '12px', justifyContent: 'flex-end' }}>
          <button 
            className="btn btn-secondary"
            onClick={() => navigate('/')}
          >
            取消
          </button>
          <button 
            className="btn btn-primary"
            onClick={handleSubmit}
            disabled={loading}
          >
            {loading ? '提交中...' : '提交记录'}
          </button>
        </div>
      </div>
    </div>
  )
}

export default RecordPage
