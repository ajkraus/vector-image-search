import './Header.css'

export default function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo-section">
          <div className="logo-icon">🔍</div>
          <div>
            <h1 className="logo-text">SearchVec</h1>
            <p className="logo-tagline">Visual Search Engine</p>
          </div>
        </div>
        <nav className="header-nav">
          <a href="#" className="nav-link">Docs</a>
          <a href="#" className="nav-link">API</a>
          <a href="#" className="nav-link">Settings</a>
        </nav>
      </div>
    </header>
  )
}
