import { useState } from 'react'
import axios from 'axios'

export default function Home() {
  const [prompt, setPrompt] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    
    try {
      const response = await axios.post('http://127.0.0.1:5000/api/prepare-lesson', {
        prompt: prompt
      })
      setResult(response.data)
    } catch (error) {
      console.error('Error:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      padding: '20px'
    }}>
      <div style={{
        maxWidth: '1200px',
        margin: '0 auto',
        backgroundColor: 'white',
        borderRadius: '20px',
        padding: '30px',
        boxShadow: '0 20px 40px rgba(0,0,0,0.1)'
      }}>
        <div style={{ textAlign: 'center', marginBottom: '30px' }}>
          <h1 style={{
            fontSize: '2.5rem',
            color: '#4a5568',
            marginBottom: '10px',
            fontWeight: 'bold'
          }}>🎓 AI智能备课助手</h1>
          <p style={{
            fontSize: '1.2rem',
            color: '#718096',
            margin: 0
          }}>专为中学生Python编程课程设计</p>
        </div>
        
        <form onSubmit={handleSubmit} style={{ marginBottom: '30px' }}>
          <div style={{ marginBottom: '20px' }}>
            <label style={{
              display: 'block',
              fontSize: '1.1rem',
              fontWeight: 'bold',
              color: '#4a5568',
              marginBottom: '10px'
            }}>
              📝 请描述您的备课需求：
            </label>
            <textarea
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              placeholder="例如：为初中生设计Python变量和数据类型课程，包含基础概念、实例演示和练习题..."
              style={{
                width: '100%',
                height: '120px',
                padding: '15px',
                border: '2px solid #e2e8f0',
                borderRadius: '12px',
                fontSize: '1rem',
                resize: 'vertical',
                outline: 'none',
                transition: 'border-color 0.3s',
                fontFamily: 'inherit'
              }}
              onFocus={(e) => e.target.style.borderColor = '#667eea'}
              onBlur={(e) => e.target.style.borderColor = '#e2e8f0'}
            />
          </div>
          <button 
            type="submit" 
            disabled={loading || !prompt.trim()}
            style={{
              backgroundColor: loading ? '#a0aec0' : '#667eea',
              color: 'white',
              border: 'none',
              padding: '15px 30px',
              fontSize: '1.1rem',
              fontWeight: 'bold',
              borderRadius: '12px',
              cursor: loading ? 'not-allowed' : 'pointer',
              transition: 'all 0.3s',
              boxShadow: '0 4px 12px rgba(102, 126, 234, 0.3)'
            }}
            onMouseOver={(e) => {
              if (!loading && prompt.trim()) {
                e.target.style.backgroundColor = '#5a67d8'
                e.target.style.transform = 'translateY(-2px)'
              }
            }}
            onMouseOut={(e) => {
              e.target.style.backgroundColor = loading ? '#a0aec0' : '#667eea'
              e.target.style.transform = 'translateY(0)'
            }}
          >
            {loading ? '🤖 AI正在努力备课中...' : '🚀 开始智能备课'}
          </button>
        </form>

        {result && (
          <div>
            <h2 style={{
              fontSize: '2rem',
              color: '#4a5568',
              textAlign: 'center',
              marginBottom: '30px',
              fontWeight: 'bold'
            }}>✨ 备课成果展示</h2>
            
            <div style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(auto-fit, minmax(500px, 1fr))',
              gap: '20px'
            }}>
              {[
                { key: 'outline', title: '📋 课程大纲', icon: '📋', color: '#48bb78' },
                { key: 'teaching_guide', title: '👨‍🏫 教学指导', icon: '👨‍🏫', color: '#ed8936' },
                { key: 'courseware', title: '📚 课件内容', icon: '📚', color: '#4299e1' },
                { key: 'handout', title: '📄 课堂讲义', icon: '📄', color: '#9f7aea' },
                { key: 'homework', title: '✏️ 课后作业', icon: '✏️', color: '#f56565' }
              ].map(({ key, title, icon, color }) => (
                <div key={key} style={{
                  backgroundColor: '#f7fafc',
                  border: `3px solid ${color}`,
                  borderRadius: '15px',
                  padding: '20px',
                  boxShadow: '0 8px 16px rgba(0,0,0,0.1)',
                  transition: 'transform 0.3s'
                }}
                onMouseOver={(e) => e.currentTarget.style.transform = 'translateY(-5px)'}
                onMouseOut={(e) => e.currentTarget.style.transform = 'translateY(0)'}
                >
                  <h3 style={{
                    fontSize: '1.3rem',
                    color: color,
                    marginBottom: '15px',
                    fontWeight: 'bold',
                    display: 'flex',
                    alignItems: 'center',
                    gap: '8px'
                  }}>
                    <span style={{ fontSize: '1.5rem' }}>{icon}</span>
                    {title}
                  </h3>
                  <div style={{
                    backgroundColor: 'white',
                    padding: '15px',
                    borderRadius: '10px',
                    border: '1px solid #e2e8f0',
                    maxHeight: '300px',
                    overflowY: 'auto'
                  }}>
                    <pre style={{
                      whiteSpace: 'pre-wrap',
                      fontSize: '0.9rem',
                      lineHeight: '1.6',
                      color: '#4a5568',
                      margin: 0,
                      fontFamily: 'inherit'
                    }}>
                      {result[key]}
                    </pre>
                  </div>
                </div>
              ))}
            </div>
            
            <div style={{
              textAlign: 'center',
              marginTop: '30px',
              padding: '20px',
              backgroundColor: '#e6fffa',
              borderRadius: '15px',
              border: '2px solid #38b2ac'
            }}>
              <p style={{
                fontSize: '1.1rem',
                color: '#2d3748',
                margin: '0 0 15px 0',
                fontWeight: 'bold'
              }}>
                🎉 备课完成！您可以根据以上内容开始精彩的Python编程课程了！
              </p>
              
              {result.ppt_download_url && (
                <a 
                  href={`http://localhost:5000${result.ppt_download_url}`}
                  download
                  style={{
                    display: 'inline-block',
                    backgroundColor: '#38b2ac',
                    color: 'white',
                    padding: '12px 24px',
                    borderRadius: '8px',
                    textDecoration: 'none',
                    fontWeight: 'bold',
                    fontSize: '1rem',
                    transition: 'all 0.3s',
                    boxShadow: '0 4px 8px rgba(0,0,0,0.1)'
                  }}
                  onMouseOver={(e) => {
                    e.target.style.backgroundColor = '#319795'
                    e.target.style.transform = 'translateY(-2px)'
                  }}
                  onMouseOut={(e) => {
                    e.target.style.backgroundColor = '#38b2ac'
                    e.target.style.transform = 'translateY(0)'
                  }}
                >
                  📥 下载PPT课件
                </a>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}
