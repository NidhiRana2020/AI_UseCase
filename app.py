# app.py
"""
Streamlit app to set OPENAI_API_KEY and run example OpenAI request (optional).
Features:
 - Enter API key (session-only)
 - Persist key to a local .env file (optional)
 - Show quick OS-specific instructions to persist to user environment (PowerShell / bash)
 - Safe handling and helpful error messages
 - Placeholder area for your main app logic (replace with your real functionality)
"""

import os
import textwrap
from pathlib import Path

import streamlit as st

# Optional: import openai only if you plan to call the API here.
# Put import inside function to avoid failing if package not installed.
# import openai


# ---------- Helpers ----------
def save_key_to_session(key: str) -> None:
    """Store key in Streamlit session state and set in process env for immediate use."""
    st.session_state["OPENAI_API_KEY"] = key
    if key:
        os.environ["OPENAI_API_KEY"] = key
    else:
        os.environ.pop("OPENAI_API_KEY", None)


def save_key_to_dotenv(key: str, path: str = ".env") -> Path:
    """
    Persist key to a local .env file (overwrites existing OPENAI_API_KEY line if present).
    Returns path of file written.
    """
    p = Path(path)
    lines = []
    if p.exists():
        lines = p.read_text().splitlines()
    # Filter out old OPENAI_API_KEY lines
    other_lines = [ln for ln in lines if not ln.strip().startswith("OPENAI_API_KEY=")]
    # Write back with new key
    safe_key = key.replace("\"", "\\\"")
    other_lines.append(f'OPENAI_API_KEY="{safe_key}"')
    p.write_text("\n".join(other_lines) + "\n")
    return p


def get_session_key() -> str:
    return st.session_state.get("OPENAI_API_KEY", os.environ.get("OPENAI_API_KEY", ""))


def clear_session_key() -> None:
    st.session_state.pop("OPENAI_API_KEY", None)
    os.environ.pop("OPENAI_API_KEY", None)


def run_example_openai_request(prompt: str) -> str:
    """
    New-style OpenAI usage (openai>=1.0.0).
    Uses the Responses API via the OpenAI client.
    Requires: pip install openai
    """
    try:
        # New import / client pattern
        from openai import OpenAI
    except Exception as e:
        raise RuntimeError(
            "The 'openai' python package (v1.x) is required to run this example. "
            "Install with `pip install openai`."
        ) from e

    api_key = get_session_key()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not set. Please enter your API key first.")

    client = OpenAI(api_key=api_key)

    try:
        # Simple plain-text prompt -> use `input` or `instructions` depending on models/features
        resp = client.responses.create(
            model="gpt-4o-mini",   # or another model you have access to
            input=prompt
        )
        # The Responses client exposes helper `output_text` that concatenates textual output
        return getattr(resp, "output_text", None) or "".join(
            part.get("text", "") for part in getattr(resp, "output", [])
        )
    except Exception as e:
        raise RuntimeError(f"OpenAI request failed: {e}") from e

# ---------- Streamlit UI ----------
st.set_page_config(page_title="App: OPENAI_API_KEY manager", layout="centered")

st.title("OPENAI API Key — manager & quick tester")

st.write(
    "Securely provide your OpenAI API key for this session. "
    "You can keep it for the current session only, or persist to a local `.env` file."
)

# Initialize session state key container
if "OPENAI_API_KEY" not in st.session_state:
    st.session_state["OPENAI_API_KEY"] = os.environ.get("OPENAI_API_KEY", "")

col1, col2 = st.columns([3, 1])
with col1:
    key_input = st.text_input(
        "Enter your OpenAI API key",
        value=get_session_key(),
        type="password",
        placeholder="sk-...",
    )
with col2:
    apply_btn = st.button("Apply key")

# Buttons for actions
persist_dotenv = st.checkbox("Persist to local .env file (writes ./ .env)", value=False)
persist_info = st.expander("Why persist? (When useful)")
with persist_info:
    st.write(
        textwrap.dedent(
            """
            Persisting to `.env` is convenient for local development (your code can read it),
            but avoid committing `.env` to version control.
            If you need to persist your key to your *user environment* (Windows PowerShell or Linux/Mac bash),
            follow the instructions shown below — they must be run in your shell (the app cannot change
            your OS user environment directly for security reasons).
            """
        )
    )

if apply_btn:
    # Apply to session (immediate)
    save_key_to_session(key_input)
    st.success("API key stored for this session (process environment).")
    if persist_dotenv and key_input.strip():
        p = save_key_to_dotenv(key_input.strip())
        st.success(f"Saved OPENAI_API_KEY to {p.resolve()} (local .env).")
    elif persist_dotenv and not key_input.strip():
        st.error("Cannot persist empty key to .env.")

# Show current (masked) status
st.markdown("---")
st.subheader("Current status")

if get_session_key():
    masked = get_session_key()
    # mask all but last 4
    if len(masked) > 8:
        masked = masked[:4] + "…" + masked[-4:]
    st.write(f"API key set: `{masked}`")
    if st.button("Clear key from session"):
        clear_session_key()
        st.info("Key cleared from session and process env.")
else:
    st.info("No API key set in this session. Enter one above to use the OpenAI API.")

# Quick OS-specific instructions (user-run commands)
st.markdown("### Persist to user environment (manually run these in your shell)")

st.markdown("**Windows (PowerShell — persist for your user)**")
st.code(
    textwrap.dedent(
        """
        # Run in PowerShell (replace YOUR_KEY with your actual key)
        [Environment]::SetEnvironmentVariable("OPENAI_API_KEY","YOUR_KEY", "User")
        # Then restart your terminal / VS Code so new sessions pick it up.
        """
    ),
    language="powershell",
)

st.markdown("**Linux / macOS (bash/zsh)**")
st.code(
    textwrap.dedent(
        """
        # Append to your shell profile (e.g. ~/.bashrc or ~/.zshrc)
        echo 'export OPENAI_API_KEY="YOUR_KEY"' >> ~/.bashrc
        # Then source the file or restart your terminal:
        source ~/.bashrc
        """
    ),
    language="bash",
)

st.markdown("---")

# Optional: small example call
with st.expander("Try a quick OpenAI completion (example)"):
    example_prompt = st.text_area(
        "Example prompt",
        value="Write a friendly two-line status message saying 'Hello from Streamlit' and today's date.",
        height=120,
    )
    run_example = st.button("Run example OpenAI request")
    if run_example:
        try:
            result = run_example_openai_request(example_prompt)
            st.success("OpenAI response:")
            st.code(result)
        except Exception as exc:
            st.error(str(exc))
            # Expand debugging info
            with st.expander("Debug info"):
                st.write(
                    {
                        "session_key_present": bool(get_session_key()),
                        "env_key": bool(os.environ.get("OPENAI_API_KEY")),
                        "note": "If `openai` isn't installed, run `pip install openai` in your environment.",
                    }
                )

st.markdown("---")
st.header("Your app — replace this area with your actual code")

st.write(
    "This is a placeholder area. Replace the next block with what your original `app.py` did "
    "(e.g., monitoring GUI, charts, pages, etc.)."
)

# Example placeholder components
if st.button("Show example placeholder output"):
    st.write("Replace this with your monitoring GUI, charts, or main app features.")

st.markdown(
    """
---
**Security note:** Never share your `OPENAI_API_KEY` in public repos, screenshots, or messages.
If you persist keys to `.env`, add `.env` to your `.gitignore`.
"""
)
