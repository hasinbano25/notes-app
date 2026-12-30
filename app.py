
import streamlit as st

st.title("My Notes App")

note = st.text_area("Write your note")

if st.button("Save Note"):
    if note.strip():
        with open("notes.txt", "a") as file:
            file.write(note + "\n")
        st.success("Note Saved Successfully!")
    else:
        st.warning("Please write a note first.")

