from ml.model import SimpleModel

class Analyzer:
    def __init__(self):
        self.model = SimpleModel()

    def predict(self, features):
        return self.model.predict(features)