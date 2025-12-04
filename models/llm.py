# models/llm.py
"""
Minimal Chat model wrapper using openai.ChatCompletion (synchronous).
Provides get_chat_model(provider='openai', model_name='gpt-4o-mini', temperature=0.2)
and returns an object with .invoke(messages) where messages is a list of
simple message objects or dicts with a .content attribute or 'content' key.
"""

import os
import openai

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY") or ""
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

class SimpleChatModel:
    def __init__(self, model_name="gpt-4o-mini", temperature=0.2):
        self.model = model_name
        self.temperature = temperature

    def invoke(self, messages):
        """
        Accepts a list of messages. Each message may be:
         - an object with .content attribute, or
         - a dict with 'role' and 'content' keys.
        We'll convert to OpenAI format: {"role": "user"/"system"/"assistant", "content": "..."}
        """
        # convert messages to list of dicts
        out = []
        for m in messages:
            # If it's a dict already
            if isinstance(m, dict):
                role = m.get("role", "user")
                content = m.get("content", "")
            else:
                # try to access .content and infer role by attribute if present
                role = getattr(m, "role", None) or getattr(m, "type", None) or "user"
                content = getattr(m, "content", str(m))
            # Normalize role names that might be "HumanMessage"/"SystemMessage"
            if role in ("human", "user", "HumanMessage", "Human"):
                role = "user"
            elif role in ("assistant", "AIMessage", "AI"):
                role = "assistant"
            elif role in ("system", "SystemMessage", "System"):
                role = "system"
            out.append({"role": role, "content": content})

        # Call OpenAI ChatCompletion (synchronous)
        resp = openai.ChatCompletion.create(
            model=self.model,
            messages=out,
            temperature=self.temperature,
            max_tokens=1024,
        )
        # extract assistant content
        if resp and "choices" in resp and len(resp["choices"]) > 0:
            return resp["choices"][0]["message"]["content"]
        return ""

def get_chat_model(provider: str = "openai", model_name: str = None, temperature: float = 0.2):
    """
    Only 'openai' provider supported here. If you pass other provider names,
    this will raise an error. Keeps function name simple for your app.
    """
    provider = provider.lower() if provider else "openai"
    if provider != "openai":
        raise ValueError("This minimal implementation supports only 'openai' provider. Use provider='openai'.")
    model = model_name or os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    return SimpleChatModel(model_name=model, temperature=temperature)
