import httpx
from typing import List, Dict, Any
import json
from pydantic import BaseModel
from core.config import get_settings

class GemmaClient:
    def __init__(self, base_url: str | None = None):
        settings = get_settings()
        self.provider = settings.ai_provider
        self.base_url = base_url or settings.ollama_base_url
        self.model = settings.ollama_model
        self.google_ai_api_key = settings.google_ai_api_key
        self.google_ai_model = settings.google_ai_model
        self.client = httpx.AsyncClient(timeout=60.0)

    async def generate(self, prompt: str, max_tokens: int = 1000, temperature: float = 0.7) -> str:
        """Generate text using Gemma 4 via Ollama"""
        if self.provider == "google_ai":
            return await self._generate_google_ai(prompt, max_tokens, temperature)

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_predict": max_tokens,
                "temperature": temperature,
                "top_p": 0.9,
                "top_k": 40
            }
        }
        
        try:
            response = await self.client.post(f"{self.base_url}/api/generate", json=payload)
            response.raise_for_status()
            result = response.json()
            return result.get("response", "")
        except httpx.HTTPError:
            return self._fallback_response(prompt)

    async def chat(self, messages: List[Dict[str, str]], max_tokens: int = 1000) -> str:
        """Chat completion with message history"""
        if self.provider == "google_ai":
            prompt = "\n".join(f"{message.get('role', 'user')}: {message.get('content', '')}" for message in messages)
            return await self._generate_google_ai(prompt, max_tokens, 0.7)

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "num_predict": max_tokens,
                "temperature": 0.7
            }
        }
        
        try:
            response = await self.client.post(f"{self.base_url}/api/chat", json=payload)
            response.raise_for_status()
            result = response.json()
            return result.get("message", {}).get("content", "")
        except httpx.HTTPError:
            return "I am present, but the local Ollama model is not reachable right now."

    async def _generate_google_ai(self, prompt: str, max_tokens: int, temperature: float) -> str:
        if not self.google_ai_api_key:
            return self._fallback_response(prompt)

        sdk_response = await self._generate_google_ai_sdk(prompt, max_tokens, temperature)
        if sdk_response:
            return sdk_response

        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.google_ai_model}:generateContent"
        )
        payload = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "maxOutputTokens": max_tokens,
                "temperature": temperature,
                "topP": 0.9,
            },
        }

        try:
            response = await self.client.post(
                url,
                params={"key": self.google_ai_api_key},
                json=payload,
            )
            response.raise_for_status()
            result = response.json()
            parts = result.get("candidates", [{}])[0].get("content", {}).get("parts", [])
            return "".join(part.get("text", "") for part in parts).strip()
        except (httpx.HTTPError, KeyError, IndexError):
            return self._fallback_response(prompt)

    async def _generate_google_ai_sdk(self, prompt: str, max_tokens: int, temperature: float) -> str:
        try:
            from google import genai
        except ImportError:
            return ""

        def call_sdk() -> str:
            client = genai.Client(api_key=self.google_ai_api_key)
            response = client.models.generate_content(
                model=self.google_ai_model,
                contents=prompt,
                config={
                    "max_output_tokens": max_tokens,
                    "temperature": temperature,
                    "top_p": 0.9,
                },
            )
            return getattr(response, "text", "") or ""

        try:
            return await self._run_blocking(call_sdk)
        except Exception:
            return ""

    async def _run_blocking(self, func):
        import asyncio

        return await asyncio.to_thread(func)

    def _fallback_response(self, prompt: str) -> str:
        if "Output as JSON with keys: state_changes, potential_events, narration_cues" in prompt:
            return json.dumps({
                "state_changes": {
                    "unrest": 0.32,
                    "new_events": [
                        {
                            "type": "political_tension",
                            "description": "The chamber grows more alert as senators weigh the consequences.",
                        }
                    ],
                },
                "potential_events": [],
                "narration_cues": {
                    "scene": "A tense gathering in the seat of power",
                    "mood": "Watchful",
                    "stakes": "Rising",
                },
            })

        if "You are the Cinematic Narration Engine" in prompt:
            return (
                "The hall tightens around the moment. Whispers pass between polished benches, "
                "and every gesture seems to test the fragile balance of power."
            )

        return (
            "I answer with measured caution, watching how this choice may alter the balance "
            "between ambition, loyalty, and survival."
        )

    async def close(self):
        await self.client.aclose()

# Singleton instance
gemma_client = GemmaClient()
