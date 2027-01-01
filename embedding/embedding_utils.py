import numpy as np

def consine_similarity(embedding_1, embedding_2):

    dot_product = np.dot(
        embedding_1,
        embedding_2
    )

    norm1 = np.linalg.norm(embedding_1)
    norm2 = np.linalg.norm(embedding_2)

    if norm1 == 0 or norm2 == 0:
        raise ValueError("Zero vector is valid")

    similarity = dot_product / (norm1 * norm2)

    return float(similarity)

def euclidean_distance(embeddin_1, embedding_2):
    distance = np.linalg.norm(
        embeddin_1 - embedding_2
    )

    return float(distance)


def compare_embeddings(embedding_a, embedding_b):

    similarity = consine_similarity(
        embedding_a,
        embedding_b
    )

    distance = euclidean_distance(
        embedding_a,
        embedding_b
    )

    print("Cosine Similarity: ", similarity)
    print("Euclidean Distance: ", distance)