import React from 'react'

function PromptInput({ prompt, setPrompt, onGenerate, loading, contextLimit }) {
  const estimatedTokens = Math.ceil(prompt.length / 4)
  const isExceeded = estimatedTokens > contextLimit

  return (
    <div className="prompt-section">
      <h2 className="section-title">Prompt</h2>
      <textarea
        value={prompt}
        onChange={(e) => setPrompt(e.target.value)}
        placeholder="Enter your prompt here..."
        className="prompt-box"
        disabled={loading}
      />

      {isExceeded && (
        <div className="warning-message" style={{ marginTop: '10px', marginBottom: '10px' }}>
          ⚠️ Input exceeds selected context limit.
          <div style={{ marginTop: '5px', fontSize: '12px' }}>
            Estimated: {estimatedTokens.toLocaleString()} tokens | Limit: {contextLimit.toLocaleString()} tokens
          </div>
        </div>
      )}

      <button
        onClick={onGenerate}
        disabled={loading || !prompt.trim()}
        style={{ marginTop: '10px' }}
      >
        {loading ? 'Running...' : 'RUN EXPERIMENT'}
      </button>
    </div>
  )
}

export default PromptInput
