import { useState } from 'react'
import axios from 'axios'
import './SearchPage.css'

function SearchPage() {
  const [searchQuery, setSearchQuery] = useState('')
  const [searchResults, setSearchResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [activeTab, setActiveTab] = useState('text')

  const handleTextSearch = async () => {
    if (!searchQuery.trim()) {
      setError('Please enter a search query')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const response = await axios.post('/api/search', {
        query: searchQuery,
        limit: 15
      })
      setSearchResults(response.data.results)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error performing search')
      setSearchResults([])
    } finally {
      setLoading(false)
    }
  }

  const handleImageSearch = async (event) => {
    const file = event.target.files?.[0]
    if (!file) return

    setLoading(true)
    setError(null)

    try {
      const formData = new FormData()
      formData.append('file', file)
      formData.append('limit', '15')

      const response = await axios.post('/api/search/image', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      setSearchResults(response.data.results)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error performing image search')
      setSearchResults([])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="search-page">
      <div className="search-container">
        <h1>Vector Image Search</h1>
        <p className="subtitle">Search images using text or images</p>

        <div className="tabs">
          <button
            className={`tab ${activeTab === 'text' ? 'active' : ''}`}
            onClick={() => setActiveTab('text')}
          >
            Text Search
          </button>
          <button
            className={`tab ${activeTab === 'image' ? 'active' : ''}`}
            onClick={() => setActiveTab('image')}
          >
            Image Search
          </button>
        </div>

        <div className="search-input-area">
          {activeTab === 'text' ? (
            <>
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleTextSearch()}
                placeholder="Enter your search query... (e.g., 'mountain landscape')"
                className="search-input"
              />
              <button onClick={handleTextSearch} className="search-button" disabled={loading}>
                {loading ? 'Searching...' : 'Search'}
              </button>
            </>
          ) : (
            <label className="image-upload">
              <input
                type="file"
                accept="image/*"
                onChange={handleImageSearch}
                disabled={loading}
              />
              <span className="upload-text">
                {loading ? 'Uploading...' : 'Click to upload an image'}
              </span>
            </label>
          )}
        </div>

        {error && <div className="error-message">{error}</div>}

        <div className="results-grid">
          {searchResults.map((result, index) => (
            <div key={index} className="result-card">
              {result.thumbnail && (
                <img
                  src={result.thumbnail.startsWith('data:') ? result.thumbnail : `data:image/jpeg;base64,${result.thumbnail}`}
                  alt={result.file_name}
                  className="result-image"
                />
              )}
              <div className="result-info">
                <p className="result-filename">{result.file_name}</p>
                <p className="result-similarity">
                  Similarity: {(result.similary_score * 100).toFixed(1)}%
                </p>
              </div>
            </div>
          ))}
        </div>

        {!loading && searchResults.length === 0 && !error && (
          <div className="empty-state">
            <p>Start searching to see results</p>
          </div>
        )}
      </div>
    </div>
  )
}

export default SearchPage
