# LLM Parameter Playground

A simple, interactive web application for experimenting with LLM generation parameters and comparing outputs.

This is a **learning/experimentation tool** designed to help understand how changing LLM parameters affects generation behavior, token usage, latency, and cost.

---

## What It Does

The LLM Parameter Playground lets you:

- **Change parameters** (temperature, top-K, context limit, max output tokens)
- **Run the same prompt** with different parameter combinations
- **Compare outputs** side-by-side to observe behavioral differences
- **Track metrics** (latency, token counts, estimated cost)
- **Maintain history** of experiments in-memory
- **Visualize context usage** to understand input/output token relationships

**Key insight:** Change one parameter at a time while keeping others fixed. Then compare outputs.

---

## Tech Stack

- **Frontend:** React + Vite
- **Backend:** FastAPI + Python
- **LLM:** Google Gemini API
- **Language:** Python (backend), JavaScript (frontend)

---

## Quick Start

### Prerequisites

- Python 3.9+
- Node.js 16+ (for frontend)
- Google Gemini API key

### 1. Get Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Get API key"
3. Create a new API key
4. Copy the key

### 2. Setup Backend

```bash
cd backend

# Create and activate virtual environment
python -m venv venv

# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and add your Gemini API key
# Windows: notepad .env
# macOS/Linux: nano .env
```

Edit `.env`:
```
GEMINI_API_KEY=your_actual_api_key_here
```

Run the backend:
```bash
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 3. Setup Frontend

In a new terminal:

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

You should see:
```
  ➜  Local:   http://localhost:5173/
```

### 4. Open the App

Go to http://localhost:5173 in your browser.

---

## How to Use

### Basic Workflow

1. **Enter a prompt** in the text area (left side)
2. **Adjust parameters** using the controls (left sidebar):
   - Model: Select from available Gemini models
   - Temperature: Control randomness (0 = deterministic, 2 = chaotic)
   - Top-K: Restrict token pool (lower = more focused)
   - Context Limit: Control how much input context is sent (2K to 32K tokens)
   - Max Output Tokens: Limit response length
3. **Click "RUN EXPERIMENT"**
4. **View output** (center-right)
5. **Review metrics** (latency, token counts, cost)
6. **Modify ONE parameter** and run again
7. **Compare outputs** using the experiment history

### Experiment History

Each run is saved to an in-memory history. Click any experiment in the history list to:
- Select it for comparison (buttons A/B)
- View its parameters and output

### Comparison

1. Select two experiments using the A/B buttons in history
2. Click "Compare" button
3. View side-by-side parameters and outputs
4. Observe differences manually

**Note:** Comparison is simple and visual. You decide what differences matter.

---

## Parameters Explained

### Temperature
- **Range:** 0.0 to 2.0
- **0.0:** Deterministic, always the same output
- **0.7:** Balanced (default)
- **2.0:** Very random, highly creative but potentially incoherent
- **Use case:** Test how randomness affects creativity vs. consistency

### Top-K
- **Range:** 1 to 100
- **Lower (1-5):** Model only considers top 1-5 most likely tokens (focused)
- **Higher (40-80):** Model considers more candidates (diverse)
- **Use case:** Experiment with output diversity and token distribution

### Input Context Limit
- **Options:** 2K, 4K, 8K, 16K, 32K tokens
- **What it does:** Truncates your input prompt to this many tokens
- **Use case:** Understand how much information the model actually receives
- **Example:** Write a 20,000-word document, limit to 8K, see what fits

### Max Output Tokens
- **Range:** 100 to 2000 tokens
- **What it does:** Limits how long the response can be
- **Use case:** Control response length and cost
- **Note:** Actual output may be shorter if the model finishes early

---

## Suggested Experiments

### Experiment 1: Temperature Sensitivity
Keep all other parameters fixed. Try:
- Temperature: 0.0, 0.3, 0.7, 1.0, 1.5
- **Observe:** How creative/diverse does output become?
- **Look for:** Consistency at low temps, creativity at high temps

### Experiment 2: Top-K Effect
Keep temperature fixed at 0.7. Try:
- Top-K: 1, 5, 20, 40, 80
- **Observe:** How does output diversity change?
- **Look for:** Tight/repetitive at low K, creative at high K

### Experiment 3: Context Limit Impact
Use a long document. Keep other params fixed. Try:
- Context: 2K, 4K, 8K, 16K
- **Observe:** What gets lost as context shrinks?
- **Look for:** Information degradation with smaller contexts

### Experiment 4: Output Length Control
Keep other params fixed. Try:
- Max Output: 50, 100, 300, 500, 1000
- **Observe:** How does length affect token count and cost?
- **Look for:** Quadratic cost relationship

### Experiment 5: Model Behavior
Once you add another model (optional):
- Send identical prompt to both
- Compare outputs
- **Observe:** Model personality differences

---

## Project Structure

```
llm-playground/
│
├── backend/
│   ├── main.py              # FastAPI app, endpoints
│   ├── llm.py               # Gemini API interaction, token handling
│   ├── models.py            # Pydantic request/response schemas
│   ├── config.py            # Model configs, defaults
│   ├── requirements.txt      # Python dependencies
│   ├── .env.example         # Example environment variables
│   └── .gitignore
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ParameterControls.jsx    # Parameter sliders/selects
│   │   │   ├── PromptInput.jsx          # Prompt textarea
│   │   │   ├── OutputDisplay.jsx        # Output display
│   │   │   ├── MetricsDisplay.jsx       # Token/cost metrics
│   │   │   ├── ExperimentHistory.jsx    # History list
│   │   │   └── Comparison.jsx           # Side-by-side comparison
│   │   ├── App.jsx           # Main app, state management
│   │   ├── App.css           # Styling
│   │   └── main.jsx          # Entry point
│   ├── package.json
│   ├── vite.config.js
│   ├── index.html
│   ├── .gitignore
│   └── public/
│
└── README.md
```

---

## API Endpoints

### `GET /api/health`
Health check.

### `GET /api/models`
Get available models and their configs.

**Response:**
```json
{
  "gemini-1.5-flash": {
    "display_name": "Gemini 1.5 Flash",
    "supports_temp": true,
    "temp_min": 0.0,
    "temp_max": 2.0,
    ...
  }
}
```

### `GET /api/defaults`
Get default parameter values.

**Response:**
```json
{
  "model": "gemini-1.5-flash",
  "temperature": 0.7,
  "top_k": 40,
  "context_limit": 8000,
  "max_output_tokens": 500,
  "context_limit_options": [2000, 4000, 8000, 16000, 32000],
  "max_output_token_options": [100, 300, 500, 1000, 2000]
}
```

### `POST /api/generate`
Generate LLM output.

**Request:**
```json
{
  "model": "gemini-1.5-flash",
  "prompt": "Explain recursion in one sentence.",
  "temperature": 0.7,
  "top_k": 40,
  "context_limit": 8000,
  "max_output_tokens": 500
}
```

**Response:**
```json
{
  "output": "Recursion is when a function calls itself with simpler inputs until reaching a base case.",
  "model": "gemini-1.5-flash",
  "latency_ms": 1234.5,
  "input_tokens": 15,
  "output_tokens": 20,
  "total_tokens": 35,
  "estimated_cost": 0.000042,
  "parameters": {
    "temperature": 0.7,
    "top_k": 40,
    "context_limit": 8000,
    "max_output_tokens": 500
  }
}
```

---

## Metrics

### Latency
- Time (in seconds) for the LLM to generate the response
- Includes API call overhead

### Input Tokens
- Number of tokens in your prompt (after context truncation)

### Output Tokens
- Number of tokens in the generated response

### Total Tokens
- input_tokens + output_tokens

### Estimated Cost
- Calculated based on:
  - Gemini pricing (per 1M tokens)
  - Actual token counts from the API
  - Formula: (input_tokens / 1M * input_price) + (output_tokens / 1M * output_price)

---

## Error Handling

### "Missing GEMINI_API_KEY"
Set the key in `.env`:
```
GEMINI_API_KEY=your_key_here
```

### "Invalid API key"
Verify your Gemini API key is correct.

### "Input exceeds context limit"
The prompt is too long. Either:
- Increase the context limit slider
- Shorten your prompt

### "Backend not running"
Make sure you ran `python main.py` in the backend directory.

---

## Limitations & Notes

1. **Token estimation:** Input token count is estimated (1 token ≈ 4 chars). The backend gets actual counts from Gemini.
2. **Context truncation:** If input exceeds the selected limit, it's truncated. The UI warns you.
3. **In-memory history:** Experiments are stored only in the browser's memory. Refresh = lost history.
4. **No database:** This is intentional for simplicity.
5. **Pricing:** Estimates are based on public Gemini pricing. Actual charges may vary.
6. **Rate limiting:** If you run many experiments quickly, you may hit API rate limits.

---

## Extending the Playground

### Add Another Model

1. **backend/config.py:**
```python
GEMINI_MODELS = {
    "existing-model": {...},
    "new-model": {
        "display_name": "New Model",
        "supports_temp": True,
        "temp_min": 0.0,
        "temp_max": 2.0,
        # ... other config
        "pricing": {
            "input_per_million": 1.0,
            "output_per_million": 2.0,
        },
    },
}
```

2. Make sure the model name matches the actual Gemini model ID.

### Add Another LLM Provider

1. Create `backend/llm_openai.py` (for OpenAI, or similar)
2. Update `backend/llm.py` to dispatch based on model name
3. Update `backend/config.py` with new model configs
4. The frontend doesn't need changes

### Persistent History

Add a SQLite database:
1. Use SQLAlchemy in backend
2. Create an Experiment table
3. Add `POST /api/experiments` to save
4. Add `GET /api/experiments` to load
5. Frontend loads on startup

---

## Troubleshooting

### Frontend won't connect to backend
- Ensure backend is running on http://localhost:8000
- Check browser console for CORS errors
- Verify firewall allows connections

### Gemini API calls fail
- Verify API key is correct
- Check you haven't exceeded quota/rate limits
- Ensure model name in config matches real Gemini model IDs

### Slow responses
- Large prompts take longer
- High max output tokens increase latency
- Gemini may be busy; try again

---

## License

This is a personal learning project. Use freely for experimentation.

---

## Questions?

Refer to:
- [Gemini API docs](https://ai.google.dev)
- [FastAPI docs](https://fastapi.tiangolo.com)
- [React docs](https://react.dev)
