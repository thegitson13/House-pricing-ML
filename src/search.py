from sklearn.neighbors import NearestNeighbors

class Neighbor:
    def __init__(self, features):
        self.features = features
        self.search_model = NearestNeighbors()

    def train_neighbors(self):
        self.search_model.fit(self.features)

    def similar_neighbors(self, position, count=5):
        neighbors_count = min(count + 1, len(self.features))

        distances, positions = self.search_model.kneighbors(
            self.features[[position]],
            n_neighbors=neighbors_count
        )

        mask = positions[0] != position

        return positions[0][mask][:count], distances[0][mask][:count]