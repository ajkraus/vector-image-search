import { Link } from 'react-router-dom'
import './Header.css'

export default function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <Link to="/" className="logo-section" style={{ textDecoration: 'none', color: 'inherit' }}>
          <div className="logo-icon">🔍</div>
          <div>
            <h1 className="logo-text">SearchVec</h1>
            <p className="logo-tagline">Visual Search Engine</p>
          </div>
        </Link>
        <nav className="header-nav">
          <Link to="/docs" className="nav-link">Docs</Link>
          <Link to="/settings" className="nav-link">Settings</Link>
        </nav>
      </div>
    </header>
  )
}
