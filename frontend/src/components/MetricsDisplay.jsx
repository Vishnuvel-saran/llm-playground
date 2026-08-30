import React from 'react'

function MetricsDisplay({ metrics }) {
  if (!metrics) return null

  return (
    <div className="metrics-panel">
      <div className="metric">
        <div className="metric-label">Latency</div>
        <div className="metric-value">{(metrics.latency_ms / 1000).toFixed(2)}s</div>
      </div>

      <div className="metric">
        <div className="metric-label">Input Tokens</div>
        <div className="metric-value">{metrics.input_tokens.toLocaleString()}</div>
      </div>

      <div className="metric">
        <div className="metric-label">Output Tokens</div>
        <div className="metric-value">{metrics.output_tokens.toLocaleString()}</div>
      </div>

      <div className="metric">
        <div className="metric-label">Total Tokens</div>
        <div className="metric-value">{metrics.total_tokens.toLocaleString()}</div>
      </div>

      <div className="metric">
        <div className="metric-label">Estimated Cost</div>
        <div className="metric-value">${metrics.estimated_cost.toFixed(6)}</div>
      </div>
    </div>
  )
}

export default MetricsDisplay
