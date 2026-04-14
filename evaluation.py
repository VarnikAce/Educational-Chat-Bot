def evaluate_response(response):
    # Simple evaluation metrics
    word_count = len(response.split())
    sentence_count = response.count('.')

    return {
        "word_count": word_count,
        "sentence_count": sentence_count
    }


if __name__ == "__main__":
    sample = "Photosynthesis is the process by which plants make food."
    print(evaluate_response(sample))