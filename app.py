import streamlit as st
import json
from pathlib import Path

NOTES_FILE = Path("notes.json")

st.title("ナレッジ共有システム(プロトタイプ)")

name = st.text_input("あなたの名前を入力してください")

if name:
    st.write(f"こんにちは、{name}さん！")

st.divider()

st.header("ナレッジ登録")

if "notes" not in st.session_state:
    if NOTES_FILE.exists():
        st.session_state.notes = json.loads(NOTES_FILE.read_text())
    else:
        st.session_state.notes = []

with st.form("add_note_form"):
    title = st.text_input("タイトル")
    content = st.text_area("NotebookLMの内容を貼り付け")
    submitted = st.form_submit_button("保存")

if submitted and title and content:
    st.session_state.notes.append({"title": title, "content": content})
    NOTES_FILE.write_text(json.dumps(st.session_state.notes, ensure_ascii=False, indent=2))

st.subheader("登録済みのナレッジ一覧")

for note in st.session_state.notes:
    with st.expander(note["title"]):
        st.write(note["content"])
