import React from 'react'

function ParameterControls({
  model,
  setModel,
  temperature,
  setTemperature,
  topK,
  setTopK,
  contextLimit,
  setContextLimit,
  maxOutputTokens,
  setMaxOutputTokens,
  models,
  contextLimitOptions,
  currentModelConfig,
}) {
  const modelList = Object.entries(models).map(([key, value]) => ({
    id: key,
    name: value.display_name || key,
  }))

  return (
    <div>
      <h2 className="section-title">Parameters</h2>

      <div className="control-group">
        <label className="control-label">
          Model
          {!currentModelConfig.display_name && <span className="control-warning">Loading...</span>}
        </label>
        <select value={model} onChange={(e) => setModel(e.target.value)}>
          {modelList.map((m) => (
            <option key={m.id} value={m.id}>
              {m.name}
            </option>
          ))}
        </select>
      </div>

      {currentModelConfig.supports_temp ? (
        <div className="control-group">
          <label className="control-label">
            Temperature
            <span className="control-value">{temperature.toFixed(1)}</span>
          </label>
          <input
            type="range"
            min={currentModelConfig.temp_min || 0}
            max={currentModelConfig.temp_max || 2.0}
            step="0.1"
            value={temperature}
            onChange={(e) => setTemperature(parseFloat(e.target.value))}
          />
          <div style={{ fontSize: '12px', color: '#666', marginTop: '4px' }}>
            {currentModelConfig.temp_min || 0} to {currentModelConfig.temp_max || 2.0}
          </div>
        </div>
      ) : (
        <div className="control-group">
          <label className="control-label">Temperature</label>
          <div className="control-warning">Not supported by this model</div>
        </div>
      )}

      {currentModelConfig.supports_top_k ? (
        <div className="control-group">
          <label className="control-label">
            Top-K
            <span className="control-value">{topK}</span>
          </label>
          <input
            type="range"
            min={currentModelConfig.top_k_min || 1}
            max={currentModelConfig.top_k_max || 100}
            step="1"
            value={topK}
            onChange={(e) => setTopK(parseInt(e.target.value))}
          />
          <div style={{ fontSize: '12px', color: '#666', marginTop: '4px' }}>
            {currentModelConfig.top_k_min || 1} to {currentModelConfig.top_k_max || 100}
          </div>
        </div>
      ) : (
        <div className="control-group">
          <label className="control-label">Top-K</label>
          <div className="control-warning">Not supported by this model</div>
        </div>
      )}

      <div className="control-group">
        <label className="control-label">
          Input Context Limit
          <span className="control-value">{(contextLimit / 1000).toFixed(0)}K</span>
        </label>
        <select value={contextLimit} onChange={(e) => setContextLimit(parseInt(e.target.value))}>
          {contextLimitOptions.map((option) => (
            <option key={option} value={option}>
              {(option / 1000).toFixed(0)}K tokens
            </option>
          ))}
        </select>
        {currentModelConfig.context_window && (
          <div style={{ fontSize: '12px', color: '#666', marginTop: '4px' }}>
            Model max: {(currentModelConfig.context_window / 1000000).toFixed(1)}M tokens
          </div>
        )}
      </div>

      {currentModelConfig.supports_max_output_tokens ? (
        <div className="control-group">
          <label className="control-label">
            Max Output Tokens
            <span className="control-value">{maxOutputTokens}</span>
          </label>
          <input
            type="range"
            min={currentModelConfig.max_output_tokens_min || 100}
            max={currentModelConfig.max_output_tokens_max || 2000}
            step="100"
            value={maxOutputTokens}
            onChange={(e) => setMaxOutputTokens(parseInt(e.target.value))}
          />
          <div style={{ fontSize: '12px', color: '#666', marginTop: '4px' }}>
            {currentModelConfig.max_output_tokens_min || 100} to {currentModelConfig.max_output_tokens_max || 2000}
          </div>
        </div>
      ) : (
        <div className="control-group">
          <label className="control-label">Max Output Tokens</label>
          <div className="control-warning">Not supported by this model</div>
        </div>
      )}
    </div>
  )
}

export default ParameterControls
