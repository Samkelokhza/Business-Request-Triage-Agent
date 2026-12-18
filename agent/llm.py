# agent/llm.py
import json, os, time
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import ValidationError

load_dotenv()
_client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

def call_json(system: str, user: str, *, model: str = "gpt-4o-mini",
              retries: int = 2) -> dict:
    """Call the LLM and return a parsed JSON object.

    Retries on malformed JSON. Raises after `retries` attempts so the
    caller can route to human review rather than guess.
    """
    last_err = None
    for attempt in range(retries + 1):
        try:
            resp = _client.chat.completions.create(
                model=model,
                temperature=0,                          # deterministic triage
                response_format={"type": "json_object"},# forces valid JSON
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user",   "content": user},
                ],
            )
            return json.loads(resp.choices[0].message.content)
        except (json.JSONDecodeError, Exception) as e:
            last_err = e
            if attempt < retries:
                time.sleep(0.5 * (attempt + 1))     # simple backoff
    raise RuntimeError(f"LLM call failed after {retries + 1} attempts: {last_err}")
