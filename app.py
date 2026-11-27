"""Streamlit front end for DSA Study Companion."""
import streamlit as st

from graph_core import create_graph, run_turn
from rag_core import build_vector_store, KNOWLEDGE_BASE

st.set_page_config(
    page_title="DSA Study Companion",
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 DSA Study Companion")
st.caption(
    "A document-grounded learning companion for Data Structures and Algorithms. "
    "Bring your own Gemini API key."
)

with st.sidebar:
    st.header("Connect")
    api_key = st.text_input(
        "Gemini API key",
        type="password",
        help="Your key is used only for this session. Do not paste it into source code or commit it.",
        placeholder="Paste your own Google AI Studio key",
    )
    st.caption("Get a key at https://aistudio.google.com/apikey")
    st.divider()
    st.subheader("What this app can do")
    st.markdown(
        "- Explain DSA concepts from its documents\n"
        "- Cite the source document for answers\n"
        "- Build a study schedule\n"
        "- Calculate DSA practice time\n"
        "- Remember follow-up questions during this session"
    )
    st.caption("Your chat and API key are not stored by this app.")

if "history" not in st.session_state:
    st.session_state.history = []
if "display_messages" not in st.session_state:
    st.session_state.display_messages = []
if "last_info" not in st.session_state:
    st.session_state.last_info = None

@st.cache_resource(show_spinner=False)
def cached_resources(key: str, _kb_stamp: str):
    vector_store = build_vector_store(key)
    graph = create_graph(key, vector_store)
    return vector_store, graph

def knowledge_stamp():
    paths = sorted(KNOWLEDGE_BASE.glob("**/*"))
    return "|".join(
        f"{p.name}:{p.stat().st_mtime_ns}:{p.stat().st_size}"
        for p in paths if p.is_file()
    )

if not api_key:
    st.info("Paste your Gemini API key in the sidebar to start.")
    st.markdown("### Try asking")
    st.write(
        "What is the difference between a stack and a queue? · "
        "Explain binary search · "
        "Create a 5-day plan for arrays, trees and graphs"
    )
    st.stop()

try:
    with st.spinner("Preparing the DSA knowledge base..."):
        _, graph = cached_resources(api_key, knowledge_stamp())
except Exception as exc:
    st.error(f"Could not prepare the knowledge base: {exc}")
    st.warning(
        "Check your API key, internet connection, and that at least three readable "
        "documents are present in knowledge_base/."
    )
    st.stop()

st.markdown("### Suggested questions")
suggestions = [
    "What is the difference between a stack and a queue?",
    "Explain binary search and its time complexity.",
    "Compare merge sort and quick sort.",
    "Create a 5-day study plan for arrays, trees and graphs.",
]
cols = st.columns(2)
for index, prompt in enumerate(suggestions):
    if cols[index % 2].button(prompt, key=f"suggestion_{index}", use_container_width=True):
        st.session_state.pending_question = prompt

for item in st.session_state.display_messages:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])
        if item.get("info"):
            info = item["info"]
            with st.expander("Route and execution path"):
                st.write(f"**Route:** `{info.get('route', 'unknown')}`")
                st.write("**Path:** " + " → ".join(info.get("path", [])))
            if info.get("sources"):
                with st.expander("Sources"):
                    for source in info["sources"]:
                        st.write(f"[{source['id']}] `{source['source']}` — chunk {source['chunk']}")
            if info.get("steps"):
                with st.expander("Agent steps"):
                    for step_no, step in enumerate(info["steps"], start=1):
                        st.markdown(f"**Step {step_no}: `{step['tool']}`**")
                        st.json(step["args"])
                        st.write(step["result"])

pending = st.session_state.pop("pending_question", None)
question = st.chat_input("Ask a DSA question or request a study calculation...")
if pending:
    question = pending

if question:
    st.session_state.display_messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer, info, new_history = run_turn(
                    graph, st.session_state.history, question
                )
                st.session_state.history = new_history
                st.session_state.display_messages.append(
                    {"role": "assistant", "content": answer, "info": info}
                )
                st.markdown(answer)
                with st.expander("Route and execution path"):
                    st.write(f"**Route:** `{info.get('route', 'unknown')}`")
                    st.write("**Path:** " + " → ".join(info.get("path", [])))
                if info.get("sources"):
                    with st.expander("Sources"):
                        for source in info["sources"]:
                            st.write(
                                f"[{source['id']}] `{source['source']}` — chunk {source['chunk']}"
                            )
                if info.get("steps"):
                    with st.expander("Agent steps"):
                        for step_no, step in enumerate(info["steps"], start=1):
                            st.markdown(f"**Step {step_no}: `{step['tool']}`**")
                            st.json(step["args"])
                            st.write(step["result"])
            except Exception as exc:
                st.error(f"Something went wrong: {exc}")
                st.info("Check your Gemini key, quota, and the deployment logs.")

if st.session_state.display_messages:
    if st.button("Clear conversation"):
        st.session_state.history = []
        st.session_state.display_messages = []
        st.rerun()
