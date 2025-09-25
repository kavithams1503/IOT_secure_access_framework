def bigcn(features):
    score = sum(features) % 10  # Dummy anomaly score
    return score