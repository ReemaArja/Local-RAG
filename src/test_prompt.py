from retriever import Retriever
from prompt_builder import PromptBuilder


def main():

    retriever = Retriever()

    results = retriever.search(
        "What is Machine Learning?"
    )

    builder = PromptBuilder()

    prompt = builder.build(
        "What is Machine Learning?",
        results
    )

    print(prompt)


if __name__ == "__main__":
    main()