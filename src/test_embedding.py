from embeddings import EmbeddingModel


def main():
    model = EmbeddingModel()

    vector = model.embed("Artificial Intelligence is amazing.")

    print(type(vector))
    print(len(vector))
    print(vector[:10])   # أول 10 قيم فقط


if __name__ == "__main__":
    main()