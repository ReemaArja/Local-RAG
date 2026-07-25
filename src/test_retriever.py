from retriever import Retriever


def main():

    retriever = Retriever()

    results = retriever.search(
        "What is Machine Learning?"
    )

    print()

    for score, text, source in results:

        print("=" * 50)
        print("Score :", score)
        print("Source:", source)
        print(text)
        print()


if __name__ == "__main__":
    main()