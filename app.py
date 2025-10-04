from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Load lightweight model
model_name = "google/flan-t5-small"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def ask_question(question):
    inputs = tokenizer(question, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=100)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)


def main():
    print("🤖 Welcome to the Local AI Q&A Bot (Flan-T5 Small)!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye 👋")
            break
        answer = ask_question(user_input)
        print(f"Bot: {answer}\n")


if __name__ == "__main__":
    main()
