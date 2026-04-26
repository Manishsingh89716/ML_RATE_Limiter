class SimpleModel:
    def predict(self, features):
        request_count, avg_gap = features

        #simple ML-like logic
        if request_count > 8 and avg_gap < 1:
            return True  # suspicious

        return False  # normal