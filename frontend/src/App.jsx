import { useState } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import Header from './components/Header'
import SearchPage from './pages/SearchPage'
import DocsPage from './pages/DocsPage'
import SettingsPage from './pages/SettingsPage'
import './App.css'

function App() {
  const [settings, setSettings] = useState({
    resultLimit: 20,
    queryExpansions: []
  })

  const handleSettingsChange = (newSettings) => {
    setSettings(newSettings)
  }

  const applyQueryExpansion = (query) => {
    if (!settings.queryExpansions || settings.queryExpansions.length === 0) {
      return query
    }

    let expandedQuery = query
    settings.queryExpansions.forEach(expansion => {
      const regex = new RegExp(`\\b${expansion.term}\\b`, 'gi')
      expandedQuery = expandedQuery.replace(regex, `${expansion.term} ${expansion.expansion}`)
    })

    return expandedQuery
  }

  return (
    <Router>
      <div className="App">
        <Header />
        <Routes>
          <Route
            path="/"
            element={<SearchPage resultLimit={settings.resultLimit} applyQueryExpansion={applyQueryExpansion} />}
          />
          <Route path="/docs" element={<DocsPage />} />
          <Route
            path="/settings"
            element={<SettingsPage settings={settings} onSettingsChange={handleSettingsChange} />}
          />
        </Routes>
      </div>
    </Router>
  )
}

export default App
