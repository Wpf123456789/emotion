import React from 'react'

interface NavigationProps {
  currentPage: string
  onNavigate: (page: string) => void
}

const Navigation: React.FC<NavigationProps> = ({ currentPage, onNavigate }) => {
  const navItems = [
    { id: 'home', label: '首页', icon: '🏠' },
    { id: 'record', label: '记录', icon: '📝' },
    { id: 'analysis', label: '分析', icon: '📊' },
    { id: 'profile', label: '我的', icon: '👤' }
  ]

  return (
    <nav style={{
      position: 'fixed',
      bottom: 0,
      left: 0,
      right: 0,
      background: 'white',
      boxShadow: '0 -2px 10px rgba(0,0,0,0.1)',
      padding: '10px 0',
      display: 'flex',
      justifyContent: 'space-around'
    }}>
      {navItems.map(item => (
        <button
          key={item.id}
          onClick={() => onNavigate(item.id)}
          style={{
            background: currentPage === item.id ? '#667eea' : 'transparent',
            color: currentPage === item.id ? 'white' : '#666',
            border: 'none',
            padding: '10px 20px',
            borderRadius: '8px',
            cursor: 'pointer',
            fontSize: '14px',
            display: 'flex',
            flexDirection: 'column',
            alignItems: 'center',
            gap: '4px',
            transition: 'all 0.3s'
          }}
        >
          <span style={{ fontSize: '20px' }}>{item.icon}</span>
          <span>{item.label}</span>
        </button>
      ))}
    </nav>
  )
}

export default Navigation
