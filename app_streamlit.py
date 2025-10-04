import streamlit as st
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load lightweight model
model_name = "google/flan-t5-small"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def ask_question(question):
    inputs = tokenizer(question, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=100)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)


# Streamlit UI
st.set_page_config(page_title="AI Q&A Bot", page_icon="🤖")
st.title("🤖 AI Q&A Bot (Local with Flan-T5 Small)")
st.write("Ask me anything!")

user_input = st.text_input("Your Question:")

if user_input:
    answer = ask_question(user_input)
    st.write("**Bot:**", answer)
