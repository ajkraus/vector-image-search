import './TextSearchBox.css'

export default function TextSearchBox({ value, onChange, onSearch, isLoading }) {
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !isLoading) {
      onSearch()
    }
  }

  return (
    <div className="text-search-box">
      <input
        type="text"
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onKeyPress={handleKeyPress}
        placeholder="Search for images... e.g., 'mountain landscape', 'people at beach'"
        className="search-input"
        disabled={isLoading}
      />
      <button
        onClick={onSearch}
        disabled={isLoading || !value.trim()}
        className="search-button"
      >
        {isLoading ? (
          <>
            <span className="spinner"></span>
            <span>Searching...</span>
          </>
        ) : (
          <>
            <span className="search-icon">🔍</span>
            <span>Search</span>
          </>
        )}
      </button>
    </div>
  )
}
