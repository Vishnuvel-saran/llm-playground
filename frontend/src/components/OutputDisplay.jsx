import React from 'react'

function OutputDisplay({ output, loading }) {
  return (
    <div className="output-section">
      <h2 className="section-title">Output</h2>
      <div className={`output-box ${!output && !loading ? 'empty' : ''}`}>
        {loading ? '⏳ Generating...' : output || 'Output will appear here'}
      </div>
    </div>
  )
}

export default OutputDisplay
