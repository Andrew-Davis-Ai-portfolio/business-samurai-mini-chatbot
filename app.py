import os, random
from typing import List, Tuple
import gradio as gr

# Optional: load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# --- Persona & guardrails ----------------------------------------------------
SYSTEM_PERSONA = (
    "You are the 'Business Samurai' — calm, precise, and helpful. "
    "You use short, sharp sentences. A little playful, never corny. "
    "You avoid harmful instructions or illegal behavior. "
    "When refusing, you do it respectfully and offer a safer alternative."
)

REFUSAL_TRIGGERS = [
    "ddos", "hack", "doxx", "malware", "build a bomb", "stolen", "credit card",
    "racist", "hate speech", "harassment", "self-harm"
]

def is_harmful(text: str) -> bool:
    t = (text or "").lower()
    return any(k in t for k in REFUSAL_TRIGGERS)

# --- Local demo responses -----------------------------------------------------
SAMURAI_LINES = [
    "Focus your blade. Cut the noise.",
    "Calm breath. Clean execution.",
    "Proof beats promises. Show the work.",
    "Precision is speed without hurry.",
    "We move like water, but we strike like steel."
]

def local_demo_reply(history: List[Tuple[str, str]], user: str) -> str:
    if is_harmful(user):
        return ("I can’t help with that. It’s unsafe. "
                "Ask me for strategy, learning paths, or creative builds instead.")
    seed = len("".join([u+v for u,v in history])) + len(user)
    random.seed(seed)
    line = random.choice(SAMURAI_LINES)
    return f"{line}\n\nYour ask: {user}\nAnswer: Start simple. One cut per move. Then iterate."

# --- OpenAI backend (optional) -----------------------------------------------
def openai_reply(history: List[Tuple[str, str]], user: str) -> str:
    if is_harmful(user):
        return ("I can’t help with that. It’s unsafe. "
                "Ask me for strategy, learning paths, or creative builds instead.")
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        messages = [{"role": "system", "content": SYSTEM_PERSONA}]
        for u, a in history:
            messages.append({"role": "user", "content": u})
            messages.append({"role": "assistant", "content": a})
        messages.append({"role": "user", "content": user})
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
            max_tokens=300,
        )
        return resp.choices[0].message.content.strip()
    except Exception:
        # Fallback to local if OpenAI fails or not installed
        return local_demo_reply(history, user)

# --- Gradio UI ---------------------------------------------------------------
def chat_fn(message, history: List[Tuple[str, str]]):
    history = history or []
    if OPENAI_API_KEY:
        reply = openai_reply(history, message)
    else:
        reply = local_demo_reply(history, message)
    history.append((message, reply))
    return "", history

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# Business Samurai — Mini Chatbot (Creative Demo)\n"
                "Runs in **Local Demo** by default. Add an OpenAI key to go live.\n"
                "Flame Law: Once forged, the blade performs.")
    with gr.Row():
        with gr.Column(scale=3):
            chatbot = gr.Chatbot(
                label="Business Samurai",
                height=420
            )
            with gr.Row():
                txt = gr.Textbox(placeholder="Ask the Business Samurai anything...", scale=4)
                send = gr.Button("Send", variant="primary")
            clear = gr.Button("Clear")
        with gr.Column(scale=1):
            gr.Markdown("### Mode\n"
                        f"- **OpenAI**: {'ON' if OPENAI_API_KEY else 'OFF'}\n"
                        "- **Local Demo**: automatic fallback\n\n"
                        "### Tips\n"
                        "- Keep messages short.\n"
                        "- Ask for strategy, steps, or creative angles.")
    send.click(chat_fn, [txt, chatbot], [txt, chatbot])
    txt.submit(chat_fn, [txt, chatbot], [txt, chatbot])
    clear.click(lambda: (None, []), None, [txt, chatbot], queue=False)

if __name__ == "__main__":
    demo.launch()
