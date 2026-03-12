# 🤖 Python AI Model Router

A lightweight Python router that lets you call **four major AI providers** through a single unified function — swap models with one parameter change.

```python
from router import get_completion

# Same function, different models
print(get_completion("What is Agentic AI?", model="gpt-4o"))
print(get_completion("What is Agentic AI?", model="gemini-2.5-flash"))
print(get_completion("What is Agentic AI?", model="claude-sonnet-4-6"))
print(get_completion("What is Agentic AI?", model="mistral-7b"))
```

---

## 🌐 Supported Models

| Model Key | Provider | Model |
|---|---|---|
| `gpt-4o` | OpenAI | GPT-4o |
| `gemini-2.5-flash` | Google | Gemini 2.5 Flash |
| `claude-sonnet-4-6` | Anthropic | Claude Sonnet 4.6 |
| `mistral-7b` | HuggingFace / Featherless AI | Mistral 7B Instruct v0.2 |

---

## ⚙️ Installation

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/python-ai-model-router.git
cd python-ai-model-router
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up your API keys**
```bash
cp .env.example .env
```
Then open `.env` and fill in your API keys (see [Getting API Keys](#-getting-api-keys) below).

---

## 🔑 Getting API Keys

| Provider | Free Tier | Link |
|---|---|---|
| OpenAI | No (pay per use) | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) |
| Google Gemini | Yes (limited) | [aistudio.google.com](https://aistudio.google.com/app/apikey) |
| Anthropic Claude | No (pay per use) | [console.anthropic.com](https://console.anthropic.com/settings/keys) |
| HuggingFace | Yes (free tier) | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) |

---

## 🚀 Usage

**Basic usage**
```python
from router import get_completion

response = get_completion("Explain machine learning in simple terms", model="claude-sonnet-4-6")
print(response)
```

**Sentiment analysis example**
```python
from router import get_completion

review = """
The product exceeded my expectations. Delivery was fast and
the quality is outstanding. Highly recommend!
"""

prompt = f"""
Analyse the following customer review:
- Sentiment (positive, negative or neutral)
- Top 3 key topics mentioned

Review: {review}
"""

# Compare responses across models
for model in ["gpt-4o", "gemini-2.5-flash", "claude-sonnet-4-6", "mistral-7b"]:
    print(f"\n--- {model} ---")
    print(get_completion(prompt, model=model))
```

**Run the built-in demo**
```bash
python router.py
```

---

## 📁 Project Structure

```
python-ai-model-router/
├── router.py          # Main router with get_completion() function
├── demo.ipynb         # Jupyter notebook with working examples
├── requirements.txt   # Python dependencies
├── .env.example       # API keys template (copy to .env)
├── .gitignore         # Excludes secrets and temp files
└── README.md          # You are here
```

---

## 💡 Why This Project?

Each AI provider has a different SDK, different authentication method, and different response format. This router abstracts all of that into one clean function:

```python
# Without router — different code for every model
openai_response = openai.chat.completions.create(model="gpt-4o", messages=[...])
result = openai_response.choices[0].message.content

gemini_response = gemini_client.models.generate_content(model="models/gemini-2.5-flash", contents=prompt)
result = gemini_response.text

claude_response = claude_client.messages.create(model="claude-sonnet-4-6", ...)
result = claude_response.content[0].text

# With router — one function for all models
result = get_completion(prompt, model="gpt-4o")
result = get_completion(prompt, model="gemini-2.5-flash")
result = get_completion(prompt, model="claude-sonnet-4-6")
```

---

## 🔒 Security

- API keys are loaded from a `.env` file and never hardcoded
- `.env` is excluded from Git via `.gitignore`
- Use `.env.example` as a template — it contains no real keys

---

## 📦 Dependencies

- [openai](https://pypi.org/project/openai/) — OpenAI + HuggingFace router client
- [anthropic](https://pypi.org/project/anthropic/) — Anthropic Claude client
- [google-genai](https://pypi.org/project/google-genai/) — Google Gemini client
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Load API keys from .env

---

## 🗺️ Roadmap

- [ ] Add streaming support
- [ ] Add token usage tracking
- [ ] Add response time benchmarking across models
- [ ] Add more HuggingFace models (Llama, Qwen)
- [ ] Build a simple Flask API wrapper

---

## 📄 License

MIT License — free to use, modify and distribute.
