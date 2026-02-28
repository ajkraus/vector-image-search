import './ResultCard.css'

export default function ResultCard({ result, isLoading }) {
  if (isLoading) {
    return (
      <div className="result-card skeleton">
        <div className="skeleton-image"></div>
        <div className="skeleton-content">
          <div className="skeleton-text"></div>
          <div className="skeleton-badge"></div>
        </div>
      </div>
    )
  }

  const imageSrc = result.thumbnail.startsWith('data:')
    ? result.thumbnail
    : `data:image/jpeg;base64,${result.thumbnail}`

  const similarityPercent = (result.similary_score * 100).toFixed(0)

  return (
    <div className="result-card">
      <div className="result-image-wrapper">
        <img
          src={imageSrc}
          alt={result.file_name}
          className="result-image"
          loading="lazy"
        />
        <div className="result-overlay">
          <div className="similarity-badge">{similarityPercent}%</div>
        </div>
      </div>
      <div className="result-content">
        <h3 className="result-filename" title={result.file_name}>
          {result.file_name}
        </h3>
        <div className="similarity-bar">
          <div
            className="similarity-fill"
            style={{ width: `${similarityPercent}%` }}
          ></div>
        </div>
      </div>
    </div>
  )
}
