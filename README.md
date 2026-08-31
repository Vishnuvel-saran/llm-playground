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
- **LLM:** [OpenRouter](https://openrouter.ai) — one API key, one OpenAI-compatible endpoint, access to models from many providers (Meta, Mistral, Alibaba/Qwen, Google, etc.)
- **Language:** Python (backend), JavaScript (frontend)

> **Why OpenRouter instead of calling Gemini directly?** Google now blocks fresh API keys/projects from most Gemini 2.x models ahead of their official shutdown, and Gemini 3.5/3.6/3.7 Flash have deprecated `temperature`/`top_p`/`top_k` entirely — they're silently ignored, which defeats the point of this playground. OpenRouter forwards these parameters to whichever underlying model actually supports them, so the default models here (Llama 3.1, Mistral, Qwen) reliably show the effect. A couple of Gemini models are still listed for comparison, but they aren't the default.

---

## Quick Start

### Prerequisites

- Python 3.9+
- Node.js 16+ (for frontend)
- An OpenRouter API key

### 1. Get Your OpenRouter API Key

1. Go to [OpenRouter Keys](https://openrouter.ai/keys)
2. Sign in / create an account
3. Click "Create Key"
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

# Edit .env and add your OpenRouter API key
# Windows: notepad .env
# macOS/Linux: nano .env
```

Edit `.env`:
```
OPENROUTER_API_KEY=your_actual_api_key_here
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
   - Model: Select from available models (Llama 3.1 8B is the default and reliably honors sampling params)
   - Temperature: Control randomness (0 = deterministic, 2 = chaotic)
   - Top-K: Restrict token pool (lower = more focused)
   - Context Limit: Control how much input context is sent (2K to 32K tokens)
   - Max Output Tokens: Limit response length
3. **Click "RUN EXPERIMENT"**
4. **View output** (center-right)
5. **Review metrics** (latency, token counts, cost)
6. **Modify ONE parameter** and run again
7. **Compare outputs** using the experiment history

> If you pick a model that doesn't support temperature/top-K (e.g. the Gemini 3.6 Flash entry, kept here for comparison), the UI will flag it — that model will ignore those sliders no matter what you set them to.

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
- **Note:** Effects are most visible on open-ended/creative prompts. Short factual prompts often have one dominant token regardless of temperature.

### Top-K
- **Range:** 1 to 100
- **Lower (1-5):** Model only considers top 1-5 most likely tokens (focused)
- **Higher (40-80):** Model considers more candidates (diverse)
- **Use case:** Experiment with output diversity and token distribution
- **Note:** OpenRouter forwards `top_k` only to models that support it; unsupported models ignore it silently and the UI will say so.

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
Send an identical prompt to a few different models (e.g. Llama 3.1 8B, Mistral 7B, Qwen 2.5 72B):
- Compare outputs at the same temperature/top-K
- **Observe:** Model "personality" differences
- **Bonus:** Try the Gemini 3.6 Flash entry alongside a supported model at the same settings, to see firsthand how it ignores temperature/top-K while the others don't.

---

## Project Structure

```
llm-playground/
│
├── backend/
│   ├── main.py              # FastAPI app, endpoints
│   ├── llm.py               # OpenRouter API interaction, token handling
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
│   │   │   ├── MetricsDisplay.jsx       # Token/cost metrics + "param ignored" warnings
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
  "meta-llama/llama-3.1-8b-instruct": {
    "display_name": "Llama 3.1 8B Instruct",
    "supports_temp": true,
    "supports_top_k": true,
    "temp_min": 0.0,
    "temp_max": 2.0,
    ...
  },
  "google/gemini-3.6-flash": {
    "display_name": "Gemini 3.6 Flash (temp/top-k deprecated by Google)",
    "supports_temp": false,
    "supports_top_k": false,
    ...
  }
}
```

### `GET /api/defaults`
Get default parameter values.

**Response:**
```json
{
  "model": "meta-llama/llama-3.1-8b-instruct",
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
  "model": "meta-llama/llama-3.1-8b-instruct",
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
  "model": "meta-llama/llama-3.1-8b-instruct",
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
  },
  "sampling_params_applied": {
    "temperature": true,
    "top_k": true
  }
}
```

`sampling_params_applied` tells you whether the selected model actually used `temperature`/`top_k` for this request, or silently ignored them.

---

## Metrics

### Latency
- Time (in seconds) for the model to generate the response
- Includes API call overhead

### Input Tokens
- Number of tokens in your prompt (after context truncation)

### Output Tokens
- Number of tokens in the generated response

### Total Tokens
- input_tokens + output_tokens

### Estimated Cost
- Calculated based on:
  - Approximate per-model pricing (per 1M tokens) — OpenRouter's own dashboard has the authoritative per-request cost
  - Actual token counts from the API's `usage` field
  - Formula: (input_tokens / 1M * input_price) + (output_tokens / 1M * output_price)

---

## Error Handling

### "Missing API key. Set OPENROUTER_API_KEY environment variable"
Set the key in `.env`:
```
OPENROUTER_API_KEY=your_key_here
```

### "HTTP 401" / "Invalid API key"
Verify your OpenRouter API key is correct at [openrouter.ai/keys](https://openrouter.ai/keys).

### "HTTP 402" / insufficient credits
OpenRouter requires credits for most models. Add credits in your OpenRouter account, or pick a free-tier model if available.

### "Input exceeds context limit"
The prompt is too long. Either:
- Increase the context limit slider
- Shorten your prompt

### "Backend not running"
Make sure you ran `python main.py` in the backend directory.

---

## Limitations & Notes

1. **Token estimation:** Input token count is estimated (1 token ≈ 4 chars) before the call; the backend reports actual counts from the API's `usage` field afterward.
2. **Context truncation:** If input exceeds the selected limit, it's truncated. The UI warns you.
3. **In-memory history:** Experiments are stored only in the browser's memory. Refresh = lost history.
4. **No database:** This is intentional for simplicity.
5. **Pricing:** Estimates are approximate. Actual charges may vary — check OpenRouter's dashboard for exact costs.
6. **Rate limiting:** If you run many experiments quickly, you may hit OpenRouter or upstream provider rate limits.
7. **Parameter support varies by model:** Not every model on OpenRouter honors `temperature`/`top_k` the same way (or at all — see the Gemini 3.6 Flash entry). Check `supports_temp`/`supports_top_k` in `/api/models` or watch for the in-app warning.

---

## Extending the Playground

### Add Another Model

**backend/config.py:**
```python
AVAILABLE_MODELS = {
    "existing-model": {...},
    "provider/new-model-slug": {
        "or_model_id": "provider/new-model-slug",  # exact OpenRouter model string
        "display_name": "New Model",
        "supports_temp": True,
        "supports_top_k": True,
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

Find the exact model slug (and whether it supports `top_k`) on [openrouter.ai/models](https://openrouter.ai/models) — each model's page lists its supported parameters.

### Add A Non-OpenRouter Provider

If you want to call a provider directly instead of through OpenRouter:
1. Create `backend/llm_<provider>.py`
2. Update `backend/llm.py` to dispatch based on model name/provider prefix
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

### API calls fail
- Verify your `OPENROUTER_API_KEY` is correct and has credits
- Check you haven't exceeded quota/rate limits
- Ensure the model slug in `config.py` matches a real OpenRouter model ID (check [openrouter.ai/models](https://openrouter.ai/models))

### Temperature/top-K don't seem to change output
- Check the `sampling_params_applied` field in the response (or the in-app warning) — the selected model may not support one or both parameters
- Try a more open-ended/creative prompt — short factual prompts can have one dominant token regardless of temperature

### Slow responses
- Large prompts take longer
- High max output tokens increase latency
- The underlying provider may be busy; try again

---

## License

This is a personal learning project. Use freely for experimentation.

---

## Questions?

Refer to:
- [OpenRouter docs](https://openrouter.ai/docs)
- [OpenRouter model list](https://openrouter.ai/models)
- [FastAPI docs](https://fastapi.tiangolo.com)
- [React docs](https://react.dev)
