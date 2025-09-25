class TrustManager:
    def __init__(self):
        self.trust_scores = {}

    def update_score(self, device_id, anomaly_score):
        # Simple trust decay model
        previous_score = self.trust_scores.get(device_id, 1.0)
        new_score = max(0.0, previous_score - anomaly_score * 0.1)
        self.trust_scores[device_id] = round(new_score, 3)

    def get_score(self, device_id):
        return self.trust_scores.get(device_id, 1.0)

    def is_trustworthy(self, device_id, threshold=0.5):
        return self.get_score(device_id) >= threshold