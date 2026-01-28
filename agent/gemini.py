import os
import json
import asyncio
import re
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing")

# Create Gemini client (NEW SDK)
client = genai.Client(api_key=API_KEY)

# ✅ Use a model that your API key DEFINITELY supports
MODEL_NAME = "models/gemini-flash-latest"



def _extract_json(text: str):
    """Safely extract JSON object from Gemini output."""
    match = re.search(r"\{[\s\S]*\}", text)
    if not match:
        return None
    try:
        return json.loads(match.group())
    except json.JSONDecodeError:
        return None


def _sync_gemini_call(prompt: str) -> str:
    """Blocking Gemini call (runs in a thread)."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if response.candidates:
        return response.candidates[0].content.parts[0].text

    return response.text or ""


async def gemini_moderate(content: str, platform_rules: str, community_rules: str):
    prompt = f"""
You are a content moderation AI.
IMPORTANT INSTRUCTIONS:
- Community rules OVERRIDE platform rules.
- If a community rule bans a topic or group,
  ANY mention of that topic/group must be rejected.
- Do NOT allow neutral, factual, or educational content
  if the community rule disallows it.

CONTENT:
{content}

PLATFORM RULES:
{platform_rules}

COMMUNITY RULES:
{community_rules}

Return ONLY valid JSON in one of these formats:

{{ "decision": "APPROVE" }}
{{ "decision": "REJECT", "reason": "<short reason>" }}
"""

    text = await asyncio.to_thread(_sync_gemini_call, prompt)

    parsed = _extract_json(text)

    if parsed is None:
        return {
            "decision": "REJECT",
            "reason": "Gemini returned invalid or unparseable output"
        }

    return parsed
