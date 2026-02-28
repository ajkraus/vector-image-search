import './SearchModeToggle.css'

export default function SearchModeToggle({ activeTab, onTabChange }) {
  return (
    <div className="mode-toggle">
      <button
        className={`mode-button ${activeTab === 'text' ? 'active' : ''}`}
        onClick={() => onTabChange('text')}
        aria-pressed={activeTab === 'text'}
      >
        <span className="mode-icon">📝</span>
        <span className="mode-label">Text Search</span>
      </button>
      <button
        className={`mode-button ${activeTab === 'image' ? 'active' : ''}`}
        onClick={() => onTabChange('image')}
        aria-pressed={activeTab === 'image'}
      >
        <span className="mode-icon">🖼️</span>
        <span className="mode-label">Image Search</span>
      </button>
    </div>
  )
}
