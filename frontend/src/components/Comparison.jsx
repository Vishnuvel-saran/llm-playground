import React from 'react'

function Comparison({ exp1, exp2, onClose }) {
  if (!exp1 || !exp2) return null

  return (
    <div className="comparison-panel">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
        <h2 className="section-title" style={{ margin: 0 }}>
          Comparison: Experiment #{exp1.id} vs #{exp2.id}
        </h2>
        <button onClick={onClose} style={{ width: 'auto', padding: '8px 16px', background: '#999' }}>
          Close
        </button>
      </div>

      <div className="comparison-grid">
        <div className="comparison-column">
          <div className="comparison-column-title">Experiment #{exp1.id}</div>

          <div className="comparison-row">
            <div className="comparison-label">Model</div>
            <div className="comparison-value">{exp1.model}</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Temperature</div>
            <div className="comparison-value">{exp1.temperature.toFixed(2)}</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Top-K</div>
            <div className="comparison-value">{exp1.topK}</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Context Limit</div>
            <div className="comparison-value">{(exp1.contextLimit / 1000).toFixed(0)}K</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Max Output Tokens</div>
            <div className="comparison-value">{exp1.maxOutputTokens}</div>
          </div>

          <div style={{ marginTop: '15px', paddingTop: '15px', borderTop: '1px solid #ddd' }}>
            <div className="comparison-row">
              <div className="comparison-label">Latency</div>
              <div className="comparison-value">{(exp1.latency_ms / 1000).toFixed(2)}s</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Input Tokens</div>
              <div className="comparison-value">{exp1.input_tokens.toLocaleString()}</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Output Tokens</div>
              <div className="comparison-value">{exp1.output_tokens.toLocaleString()}</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Total Tokens</div>
              <div className="comparison-value">{exp1.total_tokens.toLocaleString()}</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Cost</div>
              <div className="comparison-value">${exp1.estimated_cost.toFixed(6)}</div>
            </div>
          </div>

          <div style={{ marginTop: '15px', paddingTop: '15px', borderTop: '1px solid #ddd' }}>
            <div className="comparison-label">Output Preview</div>
            <div style={{ marginTop: '8px', fontSize: '12px', color: '#666', maxHeight: '150px', overflow: 'auto' }}>
              {exp1.output}
            </div>
          </div>
        </div>

        <div className="comparison-column">
          <div className="comparison-column-title">Experiment #{exp2.id}</div>

          <div className="comparison-row">
            <div className="comparison-label">Model</div>
            <div className="comparison-value">{exp2.model}</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Temperature</div>
            <div className="comparison-value">{exp2.temperature.toFixed(2)}</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Top-K</div>
            <div className="comparison-value">{exp2.topK}</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Context Limit</div>
            <div className="comparison-value">{(exp2.contextLimit / 1000).toFixed(0)}K</div>
          </div>
          <div className="comparison-row">
            <div className="comparison-label">Max Output Tokens</div>
            <div className="comparison-value">{exp2.maxOutputTokens}</div>
          </div>

          <div style={{ marginTop: '15px', paddingTop: '15px', borderTop: '1px solid #ddd' }}>
            <div className="comparison-row">
              <div className="comparison-label">Latency</div>
              <div className="comparison-value">{(exp2.latency_ms / 1000).toFixed(2)}s</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Input Tokens</div>
              <div className="comparison-value">{exp2.input_tokens.toLocaleString()}</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Output Tokens</div>
              <div className="comparison-value">{exp2.output_tokens.toLocaleString()}</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Total Tokens</div>
              <div className="comparison-value">{exp2.total_tokens.toLocaleString()}</div>
            </div>
            <div className="comparison-row">
              <div className="comparison-label">Cost</div>
              <div className="comparison-value">${exp2.estimated_cost.toFixed(6)}</div>
            </div>
          </div>

          <div style={{ marginTop: '15px', paddingTop: '15px', borderTop: '1px solid #ddd' }}>
            <div className="comparison-label">Output Preview</div>
            <div style={{ marginTop: '8px', fontSize: '12px', color: '#666', maxHeight: '150px', overflow: 'auto' }}>
              {exp2.output}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Comparison
