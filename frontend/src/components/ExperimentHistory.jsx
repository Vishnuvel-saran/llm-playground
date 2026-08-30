import React from 'react'

function ExperimentHistory({ history, onSelectForComparison, selectedForComparison, onShowComparison }) {
  return (
    <div className="history-panel">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
        <h2 className="section-title" style={{ margin: 0 }}>Experiment History</h2>
        {selectedForComparison[0] !== null && selectedForComparison[1] !== null && (
          <button
            style={{ width: 'auto', padding: '8px 16px' }}
            onClick={onShowComparison}
          >
            Compare
          </button>
        )}
      </div>

      <div className="history-list">
        {history.map((exp, idx) => (
          <div key={exp.id}>
            <div className="control-label" style={{ marginBottom: '5px' }}>
              Select for comparison:
            </div>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '10px', marginBottom: '10px' }}>
              <button
                onClick={() => onSelectForComparison(exp.id, 0)}
                style={{
                  background: selectedForComparison[0] === exp.id ? '#0066cc' : '#999',
                  width: '100%',
                  padding: '6px 12px',
                  fontSize: '12px',
                }}
              >
                A: Experiment #{exp.id}
              </button>
              <button
                onClick={() => onSelectForComparison(exp.id, 1)}
                style={{
                  background: selectedForComparison[1] === exp.id ? '#0066cc' : '#999',
                  width: '100%',
                  padding: '6px 12px',
                  fontSize: '12px',
                }}
              >
                B: Experiment #{exp.id}
              </button>
            </div>

            <div className={`history-item ${selectedForComparison.includes(exp.id) ? 'selected' : ''}`}>
              <div className="history-item-id">Experiment #{exp.id}</div>
              <div className="history-item-params">
                Model: {exp.model} | Temp: {exp.temperature.toFixed(1)} | TopK: {exp.topK} | Context: {(exp.contextLimit / 1000).toFixed(0)}K
              </div>
              <div className="history-item-metrics">
                Latency: {(exp.latency_ms / 1000).toFixed(2)}s | Tokens: {exp.total_tokens.toLocaleString()} | Cost: ${exp.estimated_cost.toFixed(6)}
              </div>
              <div style={{ marginTop: '8px', color: '#666', fontSize: '12px', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                Output preview: {exp.output.substring(0, 80)}...
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default ExperimentHistory
