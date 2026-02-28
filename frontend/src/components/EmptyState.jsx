import './EmptyState.css'

export default function EmptyState({ mode }) {
  const messages = {
    text: {
      icon: '📝',
      title: 'Start searching with text',
      description: ''
    },
    image: {
      icon: '🖼️',
      title: 'Find similar images',
      description: 'Upload a reference image to discover visually similar content.'
    }
  }

  const message = messages[mode] || messages.text

  return (
    <div className="empty-state">
      <div className="empty-icon">{message.icon}</div>
      <h2 className="empty-title">{message.title}</h2>
      <p className="empty-description">{message.description}</p>
    </div>
  )
}
