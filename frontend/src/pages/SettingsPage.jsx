import { useState, useEffect } from 'react'
import './SettingsPage.css'

export default function SettingsPage({ settings, onSettingsChange }) {
  const [resultLimit, setResultLimit] = useState(settings?.resultLimit || 20)
  const [expansions, setExpansions] = useState(settings?.queryExpansions || [])
  const [newTerm, setNewTerm] = useState('')
  const [newExpansion, setNewExpansion] = useState('')
  const [editingId, setEditingId] = useState(null)
  const [editTerm, setEditTerm] = useState('')
  const [editExpansion, setEditExpansion] = useState('')
  const [feedback, setFeedback] = useState('')

  // Notify parent of settings changes
  useEffect(() => {
    onSettingsChange({
      resultLimit,
      queryExpansions: expansions
    })
  }, [resultLimit, expansions, onSettingsChange])

  const addExpansion = () => {
    if (!newTerm.trim() || !newExpansion.trim()) {
      setFeedback('Please enter both a term and its expansion')
      setTimeout(() => setFeedback(''), 3000)
      return
    }

    if (expansions.some(e => e.term.toLowerCase() === newTerm.toLowerCase())) {
      setFeedback('This term already exists. Edit it instead.')
      setTimeout(() => setFeedback(''), 3000)
      return
    }

    setExpansions([
      ...expansions,
      {
        id: Date.now(),
        term: newTerm.trim(),
        expansion: newExpansion.trim()
      }
    ])
    setNewTerm('')
    setNewExpansion('')
    setFeedback('Query expansion added successfully!')
    setTimeout(() => setFeedback(''), 2000)
  }

  const startEdit = (expansion) => {
    setEditingId(expansion.id)
    setEditTerm(expansion.term)
    setEditExpansion(expansion.expansion)
  }

  const saveEdit = () => {
    if (!editTerm.trim() || !editExpansion.trim()) {
      setFeedback('Please enter both a term and its expansion')
      setTimeout(() => setFeedback(''), 3000)
      return
    }

    if (expansions.some(e => e.id !== editingId && e.term.toLowerCase() === editTerm.toLowerCase())) {
      setFeedback('This term already exists.')
      setTimeout(() => setFeedback(''), 3000)
      return
    }

    setExpansions(expansions.map(e =>
      e.id === editingId
        ? { ...e, term: editTerm.trim(), expansion: editExpansion.trim() }
        : e
    ))
    setEditingId(null)
    setFeedback('Query expansion updated successfully!')
    setTimeout(() => setFeedback(''), 2000)
  }

  const deleteExpansion = (id) => {
    setExpansions(expansions.filter(e => e.id !== id))
    setFeedback('Query expansion removed')
    setTimeout(() => setFeedback(''), 2000)
  }

  const exportExpansions = () => {
    const data = expansions.map(e => `${e.term},${e.expansion}`).join('\n')
    const element = document.createElement('a')
    element.setAttribute('href', 'data:text/plain;charset=utf-8,' + encodeURIComponent(data))
    element.setAttribute('download', 'query_expansions.txt')
    element.style.display = 'none'
    document.body.appendChild(element)
    element.click()
    document.body.removeChild(element)
    setFeedback('Expansions exported!')
    setTimeout(() => setFeedback(''), 2000)
  }

  return (
    <div className="settings-page">
      <div className="settings-container">
        <h1>Settings</h1>
        <p className="settings-intro">
          Customize your search experience by adjusting the number of results and creating custom query expansions.
        </p>

        {feedback && <div className="feedback-message">{feedback}</div>}

        {/* Results Limit Section */}
        <section className="settings-section">
          <div className="section-header">
            <h2>Search Results</h2>
            <p>Configure how many images are returned per search</p>
          </div>

          <div className="settings-form">
            <div className="form-group">
              <label htmlFor="result-limit" className="form-label">
                Results per search
              </label>
              <div className="form-input-row">
                <input
                  id="result-limit"
                  type="number"
                  min="5"
                  max="50"
                  value={resultLimit}
                  onChange={(e) => setResultLimit(Math.min(50, Math.max(5, parseInt(e.target.value) || 5)))}
                  className="form-input"
                />
                <span className="input-hint textmuted">
                  Between 5 and 50 results
                </span>
              </div>
              <p className="form-description">
                More results give you more options to browse, but take longer to load. Start with 20 for a good balance.
              </p>
            </div>
          </div>

          <div className="settings-preview">
            <p className="preview-label">Current setting:</p>
            <div className="preview-value">{resultLimit} images per search</div>
          </div>
        </section>

        {/* Query Expansion Section */}
        <section className="settings-section">
          <div className="section-header">
            <h2>Query Expansion</h2>
            <p>Create custom term mappings to improve search results</p>
          </div>

          <div className="expansion-info">
            <p>
              Query expansion allows you to map custom or informal terms to one or more descriptive terms that the AI model understands better. For example, you could map "doggo" to "dog, puppy, canine" so searches for "cute doggo" work well.
            </p>
          </div>

          {editingId === null ? (
            <div className="add-expansion-form">
              <h4>Add New Expansion</h4>
              <div className="form-row">
                <div className="form-group">
                  <label htmlFor="new-term" className="form-label">
                    Term to expand
                  </label>
                  <input
                    id="new-term"
                    type="text"
                    value={newTerm}
                    onChange={(e) => setNewTerm(e.target.value)}
                    placeholder="e.g., 'doggo', 'sushi', 'sunset vibes'"
                    className="form-input"
                    onKeyPress={(e) => e.key === 'Enter' && addExpansion()}
                  />
                </div>
                <div className="form-group">
                  <label htmlFor="new-expansion" className="form-label">
                    Expand to (comma-separated)
                  </label>
                  <input
                    id="new-expansion"
                    type="text"
                    value={newExpansion}
                    onChange={(e) => setNewExpansion(e.target.value)}
                    placeholder="e.g., 'dog, puppy, canine, happy animal'"
                    className="form-input"
                    onKeyPress={(e) => e.key === 'Enter' && addExpansion()}
                  />
                </div>
              </div>
              <button onClick={addExpansion} className="btn btn-primary">
                Add Expansion
              </button>
            </div>
          ) : null}

          {/* Expansions List */}
          <div className="expansions-list">
            <div className="list-header">
              <h4>Your Query Expansions</h4>
              {expansions.length > 0 && (
                <button onClick={exportExpansions} className="btn btn-secondary">
                  📥 Export
                </button>
              )}
            </div>

            {expansions.length === 0 ? (
              <div className="empty-state">
                <p>No query expansions yet.</p>
                <p className="hint">Add one above to get started!</p>
              </div>
            ) : (
              <div className="expansions-table">
                {expansions.map((expansion) => (
                  <div key={expansion.id} className="expansion-row">
                    {editingId === expansion.id ? (
                      <>
                        <div className="expansion-edit">
                          <input
                            type="text"
                            value={editTerm}
                            onChange={(e) => setEditTerm(e.target.value)}
                            className="form-input"
                            placeholder="Term"
                          />
                          <input
                            type="text"
                            value={editExpansion}
                            onChange={(e) => setEditExpansion(e.target.value)}
                            className="form-input"
                            placeholder="Expansion"
                          />
                        </div>
                        <div className="expansion-actions">
                          <button onClick={saveEdit} className="btn btn-small btn-success">
                            Save
                          </button>
                          <button
                            onClick={() => setEditingId(null)}
                            className="btn btn-small btn-secondary"
                          >
                            Cancel
                          </button>
                        </div>
                      </>
                    ) : (
                      <>
                        <div className="expansion-content">
                          <div className="expansion-term">{expansion.term}</div>
                          <div className="expansion-arrow">→</div>
                          <div className="expansion-mapping">
                            {expansion.expansion}
                          </div>
                        </div>
                        <div className="expansion-actions">
                          <button
                            onClick={() => startEdit(expansion)}
                            className="btn btn-small btn-secondary"
                          >
                            Edit
                          </button>
                          <button
                            onClick={() => deleteExpansion(expansion.id)}
                            className="btn btn-small btn-danger"
                          >
                            Delete
                          </button>
                        </div>
                      </>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>

          {expansions.length > 0 && (
            <div className="expansion-note">
              <strong>💡 How it works:</strong>
              <p>
                When you search with text, your terms are automatically expanded using these mappings. For example, if you have "doggo → dog, puppy" and search for "cute doggo", your search becomes "cute dog puppy" internally, giving you better results.
              </p>
            </div>
          )}
        </section>

        {/* Information Section */}
        <section className="settings-section settings-info">
          <h3>About Your Settings</h3>
          <ul>
            <li>Settings are stored in your browser and will persist within the current session</li>
            <li>Query expansions are applied automatically to text searches only</li>
            <li>Use the Export button to save your custom expansions for backup or sharing</li>
            <li>Clearing your browser data will reset these settings to defaults</li>
          </ul>
        </section>
      </div>
    </div>
  )
}
