import React, { useState } from 'react'
import axios from 'axios'
import toast from 'react-hot-toast'

const ProfilePage: React.FC = () => {
  const [settings, setSettings] = useState({
    reminderEnabled: true,
    reminderTime: '21:00',
    privacyMode: false
  })

  const handleSave = async () => {
    try {
      await axios.post('/api/user/settings', {
        user_id: 1,
        settings
      })
      toast.success('设置保存成功！')
    } catch (error) {
      console.error('保存失败:', error)
      toast.error('保存失败，请稍后重试')
    }
  }

  return (
    <div className="profile-page">
      <div className="container">
        <h1>👤 个人中心</h1>
        <p style={{ color: '#666', marginBottom: '24px' }}>
          管理你的偏好设置和查看历史记录
        </p>

        <div style={{ marginBottom: '24px' }}>
          <h2>提醒设置</h2>
          <div style={{ 
            padding: '20px', 
            background: '#f8f9fa', 
            borderRadius: '8px',
            marginTop: '12px'
          }}>
            <div style={{ marginBottom: '16px' }}>
              <label style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
                <input
                  type="checkbox"
                  checked={settings.reminderEnabled}
                  onChange={(e) => setSettings({
                    ...settings,
                    reminderEnabled: e.target.checked
                  })}
                />
                <span>开启每日提醒</span>
              </label>
            </div>

            {settings.reminderEnabled && (
              <div>
                <label style={{ display: 'block', marginBottom: '8px' }}>
                  提醒时间
                </label>
                <input
                  type="time"
                  value={settings.reminderTime}
                  onChange={(e) => setSettings({
                    ...settings,
                    reminderTime: e.target.value
                  })}
                  style={{ padding: '8px', borderRadius: '4px', border: '1px solid #ddd' }}
                />
              </div>
            )}
          </div>
        </div>

        <div style={{ marginBottom: '24px' }}>
          <h2>隐私设置</h2>
          <div style={{ 
            padding: '20px', 
            background: '#f8f9fa', 
            borderRadius: '8px',
            marginTop: '12px'
          }}>
            <label style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
              <input
                type="checkbox"
                checked={settings.privacyMode}
                onChange={(e) => setSettings({
                  ...settings,
                  privacyMode: e.target.checked
                })}
              />
              <div>
                <span>隐私模式</span>
                <p style={{ color: '#666', fontSize: '14px', marginTop: '4px' }}>
                  启用后，你的情绪数据将仅用于本地分析，不会被上传
                </p>
              </div>
            </label>
          </div>
        </div>

        <div style={{ marginBottom: '24px' }}>
          <h2>数据管理</h2>
          <div style={{ 
            padding: '20px', 
            background: '#f8f9fa', 
            borderRadius: '8px',
            marginTop: '12px'
          }}>
            <button className="btn btn-secondary" style={{ marginRight: '12px' }}>
              导出历史记录
            </button>
            <button className="btn btn-secondary" style={{ color: '#dc3545' }}>
              清空所有数据
            </button>
          </div>
        </div>

        <button 
          className="btn btn-primary"
          onClick={handleSave}
          style={{ width: '100%' }}
        >
          保存设置
        </button>

        <div style={{ 
          marginTop: '32px', 
          padding: '20px', 
          background: '#fff3cd', 
          borderRadius: '8px',
          borderLeft: '4px solid #ffc107'
        }}>
          <h3>⚠️ 需要帮助？</h3>
          <p style={{ color: '#666', marginTop: '8px', lineHeight: '1.6' }}>
            如果你感到持续的情绪困扰，请记得寻求专业的心理咨询帮助。
            学校心理咨询中心可以为同学们提供免费的专业支持。
          </p>
        </div>
      </div>
    </div>
  )
}

export default ProfilePage
