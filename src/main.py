from tkinter import Tk
from tkinter.filedialog import askopenfilename

from ingest import ingest
from retriever import Retriever
from prompt_builder import PromptBuilder
from chatbot import ChatBot


def main():
    print("Entered main()")

    Tk().withdraw()

    file_path = askopenfilename(
        title="Choose a document",
        filetypes=[
            ("Supported files", "*.pdf *.docx *.md *.txt"),
            ("PDF Files", "*.pdf"),
            ("Word Files", "*.docx"),
            ("Markdown Files", "*.md"),
            ("Text Files", "*.txt"),
        ]
    )

    if not file_path:
        print("No file selected.")
        return

    print("Indexing document...\n")

    try:
        ingest(file_path)
    except Exception as e:
        print(f"\nFailed to index document: {e}")
        return

    print()

    retriever = Retriever()
    builder = PromptBuilder()
    chatbot = ChatBot()

    while True:

        question = input("Ask (or type 'exit'): ")

        if question.lower() == "exit":
            break

        # Errors here (retrieval, LLM unreachable, etc.) shouldn't kill the
        # whole session -- just report and let the user try another question.
        try:
            retrieved = retriever.search(question)
            print("\nRetrieved:")
            print(retrieved)

            prompt = builder.build(question, retrieved)

            answer = chatbot.ask(prompt)

            print("\n========== ANSWER ==========\n")
            print(answer)
            print()
        except Exception as e:
            print(f"\nSomething went wrong answering that question: {e}\n")


if __name__ == "__main__":
    main()