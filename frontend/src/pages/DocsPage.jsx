import './DocsPage.css'

export default function DocsPage() {
  return (
    <div className="docs-page">
      <div className="docs-container">
        <aside className="docs-sidebar">
          <nav className="docs-nav">
            <ul>
              <li><a href="#getting-started" className="nav-item">Getting Started</a></li>
              <li><a href="#search-modes" className="nav-item">Search Modes</a></li>
              <li><a href="#text-search" className="nav-item">Text Search</a></li>
              <li><a href="#image-search" className="nav-item">Image Search</a></li>
              <li><a href="#results" className="nav-item">Understanding Results</a></li>
              <li><a href="#settings" className="nav-item">Settings & Customization</a></li>
              <li><a href="#tips" className="nav-item">Tips & Tricks</a></li>
              <li><a href="#faq" className="nav-item">FAQ</a></li>
            </ul>
          </nav>
        </aside>

        <main className="docs-content">
          <h1>SearchVec Documentation</h1>
          <p className="intro-text">
            SearchVec is a modern visual search engine that helps you find images using natural language descriptions or reference images. This guide will walk you through all the features and help you get the most out of the application.
          </p>

          <section id="getting-started" className="doc-section">
            <h2>Getting Started</h2>
            <p>
              SearchVec provides two powerful ways to search for images: text-based search and image-based search. Choose the search method that works best for your needs.
            </p>
            <div className="doc-box info">
              <strong>💡 Tip:</strong> Start with descriptive text queries to get familiar with the search capabilities.
            </div>
          </section>

          <section id="search-modes" className="doc-section">
            <h2>Search Modes</h2>
            <p>
              Use the segmented control at the top of the search box to switch between Text Search and Image Search modes.
            </p>
            <ul>
              <li><strong>📝 Text Search:</strong> Describe what you're looking for in natural language</li>
              <li><strong>🖼️ Image Search:</strong> Upload an image to find visually similar results</li>
            </ul>
          </section>

          <section id="text-search" className="doc-section">
            <h2>Text Search</h2>
            <p>
              Type a natural language description of the images you're looking for. SearchVec uses advanced AI embeddings to understand your intent and find relevant images.
            </p>
            <h4>How to write effective queries:</h4>
            <ul>
              <li>Be descriptive: "sunset over mountains" works better than "sunset"</li>
              <li>Include context: "people hiking on a trail" vs just "hiking"</li>
              <li>Mention colors and textures: "golden wheat field" vs "wheat field"</li>
              <li>Specify composition: "landscape" vs "close-up of flowers"</li>
            </ul>
            <div className="doc-box warning">
              <strong>⚠️ Note:</strong> The more specific your description, the better the results.
            </div>
          </section>

          <section id="image-search" className="doc-section">
            <h2>Image Search</h2>
            <p>
              Upload an image to find visually similar images in the database. This is useful when you want to find variations or similar compositions.
            </p>
            <h4>How to use image search:</h4>
            <ol>
              <li>Click the "Image Search" tab</li>
              <li>Drag and drop an image or click to select from your computer</li>
              <li>Wait for the search to complete</li>
              <li>Browse similar images in the results</li>
            </ol>
            <div className="doc-box info">
              <strong>💡 Tip:</strong> Image search works best with images similar in size and quality to the database.
            </div>
          </section>

          <section id="results" className="doc-section">
            <h2>Understanding Results</h2>
            <p>
              Results are displayed as a grid of image cards. Each card shows important information about the match.
            </p>
            <h4>Result Card Components:</h4>
            <ul>
              <li><strong>Image Thumbnail:</strong> The preview of the matching image</li>
              <li><strong>Filename:</strong> The name of the image file</li>
              <li><strong>Similarity Bar:</strong> Visual indicator of how closely it matches your search</li>
              <li><strong>Similarity Percentage:</strong> Shows on hover - exact match score (0-100%)</li>
            </ul>
            <h4>Similarity Scores:</h4>
            <ul>
              <li>90-100%: Excellent match, very similar to query</li>
              <li>75-89%: Good match, clearly related to query</li>
              <li>60-74%: Decent match, some relevance</li>
              <li>&lt;60%: Marginal match, may be less relevant</li>
            </ul>
          </section>

          <section id="settings" className="doc-section">
            <h2>Settings & Customization</h2>
            <p>
              Visit the Settings page to customize your search experience.
            </p>
            <h4>Available Settings:</h4>
            <ul>
              <li><strong>Results Per Search:</strong> Control how many images are returned (5-50)</li>
              <li><strong>Query Expansion:</strong> Create custom term mappings to improve search results</li>
            </ul>
            <h4>Query Expansion:</h4>
            <p>
              Query expansion allows you to define custom mappings for terms that might not be well-understood by the AI model. For example, you could map "doggo" to "dog, puppy, canine" to get better results when using informal language.
            </p>
            <div className="example-box">
              <strong>Example:</strong>
              <ul style={{ marginTop: '8px' }}>
                <li>Term: <code>doggo</code></li>
                <li>Expansion: <code>dog, puppy, canine, happy animal</code></li>
              </ul>
              <p style={{ marginTop: '8px' }}>
                Now when you search for "doggo", it automatically includes the expanded terms in your query.
              </p>
            </div>
          </section>

          <section id="tips" className="doc-section">
            <h2>Tips & Tricks</h2>
            <ul>
              <li><strong>Combine searches:</strong> Try different queries to find the perfect image</li>
              <li><strong>Use query expansion:</strong> Add custom terms for domain-specific language</li>
              <li><strong>Refine with images:</strong> Once you find a good match, use it as a reference for image search</li>
              <li><strong>Hover for details:</strong> Hover over result cards to see the exact similarity percentage</li>
              <li><strong>Adjust results count:</strong> Increase the limit if you want to browse more options</li>
              <li><strong>Be consistent:</strong> Use the same expanded terms regularly for best results</li>
            </ul>
          </section>

          <section id="faq" className="doc-section">
            <h2>Frequently Asked Questions</h2>
            
            <div className="faq-item">
              <h4>Q: Why am I getting no results?</h4>
              <p>
                A: Try rephrasing your query to be more descriptive. Very specific or unusual terms might not have good matches in the database. Query expansion can help with domain-specific terms.
              </p>
            </div>

            <div className="faq-item">
              <h4>Q: Can I save my search results?</h4>
              <p>
                A: Currently, results are not saved automatically. You can screenshot or note filenames of images you like, and use them as reference for future image searches.
              </p>
            </div>

            <div className="faq-item">
              <h4>Q: How often is the image database updated?</h4>
              <p>
                A: This depends on your administrator's update schedule. Contact your team for information about database updates.
              </p>
            </div>

            <div className="faq-item">
              <h4>Q: What image formats are supported?</h4>
              <p>
                A: For uploading, common formats like JPG, PNG, GIF, and WebP are supported. The database can contain various image formats.
              </p>
            </div>

            <div className="faq-item">
              <h4>Q: What do the similarity percentages mean exactly?</h4>
              <p>
                A: The percentages are based on vector similarity - how closely the image embedding matches your search query embedding on a scale of 0-100%. Higher percentages indicate stronger semantic matching.
              </p>
            </div>

            <div className="faq-item">
              <h4>Q: Does my search history get saved?</h4>
              <p>
                A: No. Your searches are processed but not stored. Each session is independent. Query expansion rules are also not persisted unless you export them.
              </p>
            </div>

            <div className="faq-item">
              <h4>Q: Can I use query expansion with image search?</h4>
              <p>
                A: Query expansion only applies to text searches. For image search, the visual similarity is calculated directly from the image embeddings.
              </p>
            </div>

            <div className="faq-item">
              <h4>Q: How do I get better text search results?</h4>
              <p>
                A: Use detailed, descriptive language. Include context, colors, composition, and mood. For example, "dark moody forest with fog" is better than just "forest".
              </p>
            </div>
          </section>

          <section className="doc-footer">
            <p>
              Have more questions? Check the Settings page to configure query expansion and search parameters.
            </p>
          </section>
        </main>
      </div>
    </div>
  )
}
