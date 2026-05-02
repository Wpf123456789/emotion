import React, { useState } from 'react'
import { Link } from 'react-router-dom'
import axios from 'axios'

const HomePage: React.FC = () => {
  const [quickNote, setQuickNote] = useState('')
  const [loading, setLoading] = useState(false)

  const handleQuickSubmit = async () => {
    if (!quickNote.trim()) return
    
    setLoading(true)
    try {
      await axios.post('/api/emotion/record', {
        user_id: 1,
        content: quickNote
      })
      setQuickNote('')
      alert('记录成功！')
    } catch (error) {
      console.error('提交失败:', error)
      alert('提交失败，请稍后重试')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="home-page">
      <div className="container">
        <h1>🌟 欢迎来到情绪支持平台</h1>
        <p style={{ color: '#666', marginBottom: '24px' }}>
          这里是你温暖的情绪记录空间，记录你的心情，陪伴你的成长
        </p>

        <div style={{ 
          background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
          padding: '24px',
          borderRadius: '12px',
          color: 'white',
          marginBottom: '24px'
        }}>
          <h2>✨ 今日心情如何？</h2>
          <textarea
            className="textarea"
            placeholder="写下你此刻的心情、想法或困惑..."
            value={quickNote}
            onChange={(e) => setQuickNote(e.target.value)}
            style={{ 
              marginTop: '12px',
              background: 'rgba(255,255,255,0.9)',
              color: '#333'
            }}
          />
          <button 
            className="btn btn-primary"
            onClick={handleQuickSubmit}
            disabled={loading}
            style={{ marginTop: '12px' }}
          >
            {loading ? '提交中...' : '记录心情'}
          </button>
        </div>

        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '16px' }}>
          <Link to="/record" className="card">
            <h3>📝 详细记录</h3>
            <p>更完整地记录你的情绪状态和想法</p>
          </Link>
          
          <Link to="/analysis" className="card">
            <h3>📊 情绪分析</h3>
            <p>查看你的情绪变化趋势和压力来源</p>
          </Link>
          
          <Link to="/profile" className="card">
            <h3>👤 个人中心</h3>
            <p>管理你的记录和设置</p>
          </Link>
        </div>

        <div style={{ marginTop: '32px', padding: '20px', background: '#f8f9fa', borderRadius: '8px' }}>
          <h3>💙 记住</h3>
          <p style={{ color: '#666', lineHeight: '1.6' }}>
            记录情绪是自我关爱的一种方式。这里没有评判，只有陪伴和理解。
            如果你感到持续的困扰，请记得寻求专业的帮助。
          </p>
        </div>
      </div>

      <style>{`
        .card {
          display: block;
          padding: 20px;
          background: white;
          border-radius: 8px;
          box-shadow: 0 2px 8px rgba(0,0,0,0.1);
          text-decoration: none;
          color: inherit;
          transition: transform 0.2s, box-shadow 0.2s;
        }
        .card:hover {
          transform: translateY(-4px);
          box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .card h3 {
          color: #667eea;
          margin-bottom: 8px;
        }
        .card p {
          color: #666;
          font-size: 14px;
        }
      `}</style>
    </div>
  )
}

export default HomePage
