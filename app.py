
import streamlit as st
import requests

st.set_page_config(
    page_title="DarkGPT",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #090b12;
    color: white;
}
h1, h2, h3 {
    color: #a78bfa !important;
}
.stButton button {
    background: #6d28d9;
    color: white;
    border-radius: 10px;
    border: none;
}
.stTextArea textarea {
    background: #171923;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 DarkGPT")
st.caption("Your personal AI assistant")

HF_TOKEN = st.secrets.get("HF_TOKEN", "")

MODEL = "Qwen/Qwen2.5-7B-Instruct"

def ask_ai(prompt):
    if not HF_TOKEN:
        return "API token belum dipasang. Tambahkan HF_TOKEN di Streamlit Secrets."

    url = "https://router.huggingface.co/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": "Kamu adalah DarkGPT, asisten AI yang ramah, membantu, dan menjawab dalam bahasa pengguna."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "max_tokens": 700,
        "temperature": 0.7
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=90
        )

        if response.status_code != 200:
            return f"Terjadi kesalahan API ({response.status_code}): {response.text[:500]}"

        return response.json()["choices"][0]["message"]["content"]

    except requests.RequestException as e:
        return f"Koneksi bermasalah: {e}"
    except (KeyError, ValueError):
        return "Respons AI tidak sesuai format yang diharapkan."

# SIDEBAR
with st.sidebar:
    st.title("⚙️ DarkGPT")
    page = st.radio(
        "Menu",
        ["AI Chatbot", "Summarize"]
    )

    st.markdown("---")
    st.caption("DarkGPT © 2026")

# CHATBOT
if page == "AI Chatbot":
    st.header("💬 AI Chatbot")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if st.button("🗑️ Hapus percakapan"):
        st.session_state.messages = []
        st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input("Tanyakan sesuatu kepada DarkGPT...")

    if user_input:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("DarkGPT sedang berpikir..."):
                answer = ask_ai(user_input)
                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

# SUMMARIZE
elif page == "Summarize":
    st.header("📝 Text Summarizer")
    st.write("Masukkan teks yang ingin diringkas.")

    text_input = st.text_area(
        "Teks kamu",
        height=250,
        placeholder="Tempel teks panjang di sini..."
    )

    if st.button("✨ Ringkas Sekarang"):
        if len(text_input.strip()) < 30:
            st.warning("Masukkan teks minimal 30 karakter.")
        else:
            with st.spinner("Sedang meringkas..."):
                result = ask_ai(
                    "Ringkas teks berikut dalam bahasa Indonesia. "
                    "Ambil poin-poin terpenting dan jangan mengubah makna:\n\n"
                    + text_input
                )

            st.subheader("📄 Hasil Ringkasan")
            st.write(result)

st.markdown("---")
st.caption("Powered by DarkGPT AI")
