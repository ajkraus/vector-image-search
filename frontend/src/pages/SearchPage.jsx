import { useState } from 'react'
import client from '../api/client'
import SearchModeToggle from '../components/SearchModeToggle'
import TextSearchBox from '../components/TextSearchBox'
import ImageUploadZone from '../components/ImageUploadZone'
import ResultCard from '../components/ResultCard'
import EmptyState from '../components/EmptyState'
import ErrorAlert from '../components/ErrorAlert'
import './SearchPage.css'

function SearchPage({ resultLimit = 20, applyQueryExpansion = (q) => q }) {
  const [searchQuery, setSearchQuery] = useState('')
  const [searchResults, setSearchResults] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [activeMode, setActiveMode] = useState('text')

  const handleTextSearch = async () => {
    if (!searchQuery.trim()) {
      setError('Please enter a search query')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const expandedQuery = applyQueryExpansion(searchQuery)
      const response = await client.post('/api/search', {
        query: expandedQuery,
        limit: resultLimit
      })
      setSearchResults(response.data.results)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error performing search. Please try again.')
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
      formData.append('limit', resultLimit.toString())

      const response = await client.post('/api/search/image', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      setSearchResults(response.data.results)
    } catch (err) {
      setError(err.response?.data?.detail || 'Error uploading image. Please try again.')
      setSearchResults([])
    } finally {
      setLoading(false)
    }
  }

  const handleModeChange = (mode) => {
    setActiveMode(mode)
    setSearchQuery('')
    setSearchResults([])
    setError(null)
  }

  return (
    <div className="search-page">
      <div className="page-container">
        {/* Header Section */}
        <section className="search-header">
          <h1 className="page-title">Search Images</h1>
          <p className="page-subtitle">Find images using text descriptions or reference images</p>
        </section>

        {/* Search Section */}
        <section className="search-section">
          <div className="search-box">
            <SearchModeToggle activeTab={activeMode} onTabChange={handleModeChange} />

            <div className="search-input-container">
              {activeMode === 'text' ? (
                <TextSearchBox
                  value={searchQuery}
                  onChange={setSearchQuery}
                  onSearch={handleTextSearch}
                  isLoading={loading}
                />
              ) : (
                <ImageUploadZone
                  onUpload={handleImageSearch}
                  isLoading={loading}
                />
              )}
            </div>
          </div>
        </section>

        {/* Error State */}
        {error && (
          <ErrorAlert
            message={error}
            onDismiss={() => setError(null)}
          />
        )}

        {/* Results Section */}
        <section className="results-section">
          {loading ? (
            <div className="results-grid">
              {Array.from({ length: 12 }).map((_, i) => (
                <ResultCard key={i} isLoading={true} />
              ))}
            </div>
          ) : searchResults.length > 0 ? (
            <>
              <div className="results-header">
                <h2 className="results-title">Results</h2>
                <p className="results-count">{searchResults.length} images found</p>
              </div>
              <div className="results-grid">
                {searchResults.map((result, index) => (
                  <ResultCard key={index} result={result} isLoading={false} />
                ))}
              </div>
            </>
          ) : (
            !loading && !error && <EmptyState mode={activeMode} />
          )}
        </section>
      </div>
    </div>
  )
}

export default SearchPage
