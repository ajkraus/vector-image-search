import { useState } from 'react'
import Header from './components/Header'
import SearchPage from './pages/SearchPage'
import './App.css'

function App() {
  return (
    <div className="App">
      <Header />
      <SearchPage />
    </div>
  )
}

export default App
