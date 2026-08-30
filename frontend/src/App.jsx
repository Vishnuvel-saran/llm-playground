import React, { useState, useEffect } from 'react'
import axios from 'axios'
import ParameterControls from './components/ParameterControls'
import PromptInput from './components/PromptInput'
import OutputDisplay from './components/OutputDisplay'
import MetricsDisplay from './components/MetricsDisplay'
import ExperimentHistory from './components/ExperimentHistory'
import Comparison from './components/Comparison'

const API_BASE = 'http://localhost:8001'

function App() {
  // State for parameters
  const [model, setModel] = useState('models/gemini-3.6-flash')
  const [temperature, setTemperature] = useState(0.7)
  const [topK, setTopK] = useState(40)
  const [contextLimit, setContextLimit] = useState(8000)
  const [maxOutputTokens, setMaxOutputTokens] = useState(500)
  const [prompt, setPrompt] = useState('')
  
  // State for results
  const [output, setOutput] = useState('')
  const [metrics, setMetrics] = useState(null)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  
  // State for history
  const [history, setHistory] = useState([])
  const [nextId, setNextId] = useState(1)
  
  // State for comparison
  const [selectedForComparison, setSelectedForComparison] = useState([null, null])
  const [showComparison, setShowComparison] = useState(false)
  
  // State for configuration
  const [models, setModels] = useState({})
  const [defaults, setDefaults] = useState({})
  const [contextLimitOptions, setContextLimitOptions] = useState([2000, 4000, 8000, 16000])

  // Load configuration on mount
  useEffect(() => {
    loadConfiguration()
  }, [])

  const loadConfiguration = async () => {
    try {
      const [modelsRes, defaultsRes] = await Promise.all([
        axios.get(`${API_BASE}/api/models`),
        axios.get(`${API_BASE}/api/defaults`)
      ])
      
      setModels(modelsRes.data)
      setDefaults(defaultsRes.data)
      setContextLimitOptions(defaultsRes.data.context_limit_options || [2000, 4000, 8000, 16000])
    } catch (err) {
      console.error('Failed to load configuration:', err)
      setError('Failed to load configuration. Make sure backend is running on http://localhost:8000')
    }
  }

  const handleGenerate = async () => {
    if (!prompt.trim()) {
      setError('Please enter a prompt')
      return
    }

    setLoading(true)
    setError('')
    setOutput('')
    setMetrics(null)

    try {
      const response = await axios.post(`${API_BASE}/api/generate`, {
        model,
        prompt,
        temperature,
        top_k: topK,
        context_limit: contextLimit,
        max_output_tokens: maxOutputTokens,
      })

      setOutput(response.data.output)
      setMetrics({
        latency_ms: response.data.latency_ms,
        input_tokens: response.data.input_tokens,
        output_tokens: response.data.output_tokens,
        total_tokens: response.data.total_tokens,
        estimated_cost: response.data.estimated_cost,
      })

      // Add to history
      const newExperiment = {
        id: nextId,
        model,
        temperature,
        topK,
        contextLimit,
        maxOutputTokens,
        output: response.data.output,
        latency_ms: response.data.latency_ms,
        input_tokens: response.data.input_tokens,
        output_tokens: response.data.output_tokens,
        total_tokens: response.data.total_tokens,
        estimated_cost: response.data.estimated_cost,
        prompt,
        timestamp: new Date().toLocaleTimeString(),
      }

      setHistory([newExperiment, ...history])
      setNextId(nextId + 1)
    } catch (err) {
      if (err.response?.data?.detail) {
        setError(err.response.data.detail)
      } else {
        setError(`Error: ${err.message}. Make sure backend is running.`)
      }
    } finally {
      setLoading(false)
    }
  }

  const handleSelectForComparison = (experimentId, position) => {
    const newSelected = [...selectedForComparison]
    newSelected[position] = experimentId
    setSelectedForComparison(newSelected)
  }

  const getExperimentById = (id) => {
    return history.find(exp => exp.id === id)
  }

  const currentModelConfig = models[model] || {}

  return (
    <div className="container">
      <header>
        <h1>LLM Parameter Playground</h1>
        <p className="subtitle">Experiment with LLM parameters and compare outputs</p>
      </header>

      {error && <div className="error-message">⚠️ {error}</div>}

      <div className="main-grid">
        <div className="parameters-panel">
          <ParameterControls
            model={model}
            setModel={setModel}
            temperature={temperature}
            setTemperature={setTemperature}
            topK={topK}
            setTopK={setTopK}
            contextLimit={contextLimit}
            setContextLimit={setContextLimit}
            maxOutputTokens={maxOutputTokens}
            setMaxOutputTokens={setMaxOutputTokens}
            models={models}
            contextLimitOptions={contextLimitOptions}
            currentModelConfig={currentModelConfig}
          />
        </div>

        <div className="prompt-output-panel">
          <PromptInput
            prompt={prompt}
            setPrompt={setPrompt}
            onGenerate={handleGenerate}
            loading={loading}
            contextLimit={contextLimit}
          />

          <div className="output-section">
            <OutputDisplay
              output={output}
              loading={loading}
            />
          </div>

          {metrics && (
            <>
              <MetricsDisplay metrics={metrics} />
              <div className="context-usage">
                <div className="context-usage-label">Context Usage</div>
                <div className="progress-bar">
                  <div
                    className="progress-fill"
                    style={{
                      width: `${Math.min((metrics.input_tokens / contextLimit) * 100, 100)}%`,
                    }}
                  ></div>
                </div>
                <div className="context-info">
                  {metrics.input_tokens.toLocaleString()} / {contextLimit.toLocaleString()} tokens
                </div>
              </div>
            </>
          )}
        </div>
      </div>

      {history.length > 0 && (
        <>
          <ExperimentHistory
            history={history}
            onSelectForComparison={handleSelectForComparison}
            selectedForComparison={selectedForComparison}
            onShowComparison={() => setShowComparison(true)}
          />

          {showComparison && selectedForComparison[0] !== null && selectedForComparison[1] !== null && (
            <Comparison
              exp1={getExperimentById(selectedForComparison[0])}
              exp2={getExperimentById(selectedForComparison[1])}
              onClose={() => setShowComparison(false)}
            />
          )}
        </>
      )}
    </div>
  )
}

export default App
