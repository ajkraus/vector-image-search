import './ImageUploadZone.css'
import { useRef } from 'react'

export default function ImageUploadZone({ onUpload, isLoading }) {
  const inputRef = useRef(null)

  const handleClick = () => {
    inputRef.current?.click()
  }

  const handleDragOver = (e) => {
    e.preventDefault()
    e.currentTarget.classList.add('drag-active')
  }

  const handleDragLeave = (e) => {
    e.preventDefault()
    e.currentTarget.classList.remove('drag-active')
  }

  const handleDrop = (e) => {
    e.preventDefault()
    e.currentTarget.classList.remove('drag-active')
    const files = e.dataTransfer.files
    if (files.length > 0) {
      handleFileSelect({ target: { files } })
    }
  }

  const handleFileSelect = (e) => {
    const file = e.target.files?.[0]
    if (file) {
      onUpload({ target: { files: e.target.files } })
    }
  }

  return (
    <div
      className="image-upload-zone"
      onClick={handleClick}
      onDragOver={handleDragOver}
      onDragLeave={handleDragLeave}
      onDrop={handleDrop}
      role="button"
      tabIndex={0}
    >
      <input
        ref={inputRef}
        type="file"
        accept="image/*"
        onChange={handleFileSelect}
        disabled={isLoading}
        aria-label="Upload image for search"
      />
      <div className="upload-content">
        <div className="upload-icon">🖼️</div>
        <div className="upload-text-wrapper">
          <p className="upload-title">
            {isLoading ? 'Processing image...' : 'Upload an image to search'}
          </p>
          <p className="upload-hint">Drag and drop or click to select</p>
        </div>
      </div>
    </div>
  )
}
