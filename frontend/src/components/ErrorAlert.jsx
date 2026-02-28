import './ErrorAlert.css'

export default function ErrorAlert({ message, onDismiss }) {
  return (
    <div className="error-alert" role="alert">
      <div className="error-content">
        <span className="error-icon">⚠️</span>
        <div className="error-message-wrapper">
          <p className="error-text">{message}</p>
        </div>
      </div>
      <button
        className="error-dismiss"
        onClick={onDismiss}
        aria-label="Dismiss error"
      >
        ✕
      </button>
    </div>
  )
}
