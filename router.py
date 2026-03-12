"""
python-ai-model-router
======================
A lightweight multi-model AI router that lets you call OpenAI, Google Gemini,
Anthropic Claude, and HuggingFace (Mistral) through a single unified function.

Supported models:
    - gpt-4o               (OpenAI)
    - gemini-2.5-flash     (Google Gemini)
    - claude-sonnet-4-6    (Anthropic Claude)
    - mistral-7b           (HuggingFace / Mistral via Featherless AI)

Usage:
    from router import get_completion
    response = get_completion("What is AI?", model="claude-sonnet-4-6")
    print(response)
"""

import os
import openai
from openai import OpenAI
from google import genai
import anthropic
from dotenv import load_dotenv

# ── Load API keys from .env file ──────────────────────────────────────────────
load_dotenv()

openai_key     = os.getenv("OPENAI_API_KEY")
gemini_key     = os.getenv("GEMINI_API_KEY")
claude_api_key = os.getenv("ANTHROPIC_API_KEY")
hf_key         = os.getenv("HF_API_KEY")

# ── Initialise clients ────────────────────────────────────────────────────────
openai.api_key = openai_key
gemini_client  = genai.Client(api_key=gemini_key)
claude_client  = anthropic.Anthropic(api_key=claude_api_key)


# ── Main router function ──────────────────────────────────────────────────────
def get_completion(prompt, model="claude-sonnet-4-6"):
    """
    Send a prompt to the specified AI model and return the response.

    Parameters:
        prompt (str): The input text / question to send to the model.
        model  (str): The model to use. One of:
                        "gpt-4o"            → OpenAI GPT-4o
                        "gemini-2.5-flash"  → Google Gemini 2.5 Flash
                        "claude-sonnet-4-6" → Anthropic Claude Sonnet (default)
                        "mistral-7b"        → Mistral 7B via HuggingFace

    Returns:
        str: The model's response as a plain string.
    """

    # ── OpenAI GPT-4o ─────────────────────────────────────────────────────────
    if model == "gpt-4o":
        try:
            messages = [{"role": "user", "content": prompt}]
            response = openai.chat.completions.create(
                model       = model,
                messages    = messages,
                temperature = 0.1,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"[GPT-4o Error]: {str(e)}"

    # ── Google Gemini 2.5 Flash ───────────────────────────────────────────────
    elif model == "gemini-2.5-flash":
        try:
            response = gemini_client.models.generate_content(
                model    = "models/gemini-2.5-flash",
                contents = prompt
            )
            return response.text
        except Exception as e:
            return f"[Gemini Error]: {str(e)}"

    # ── Anthropic Claude Sonnet ───────────────────────────────────────────────
    elif model == "claude-sonnet-4-6":
        try:
            response = claude_client.messages.create(
                model      = "claude-sonnet-4-6",
                max_tokens = 1024,
                messages   = [{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        except Exception as e:
            return f"[Claude Error]: {str(e)}"

    # ── Mistral 7B via HuggingFace ────────────────────────────────────────────
    elif model == "mistral-7b":
        try:
            hf_client = OpenAI(
                base_url = "https://router.huggingface.co/v1",
                api_key  = hf_key
            )
            response = hf_client.chat.completions.create(
                model    = "mistralai/Mistral-7B-Instruct-v0.2:featherless-ai",
                messages = [{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"[Mistral Error]: {str(e)}"

    # ── Unknown model ─────────────────────────────────────────────────────────
    else:
        supported = ["gpt-4o", "gemini-2.5-flash", "claude-sonnet-4-6", "mistral-7b"]
        return f"[Router Error]: Model '{model}' not configured. Supported models: {supported}"


# ── Quick test when running this file directly ────────────────────────────────
if __name__ == "__main__":
    test_prompt = "What is Agentic AI? Answer in 2 sentences."
    models      = ["gpt-4o", "gemini-2.5-flash", "claude-sonnet-4-6", "mistral-7b"]

    for m in models:
        print(f"\n{'='*60}")
        print(f"Model: {m}")
        print(f"{'='*60}")
        print(get_completion(test_prompt, model=m))
