from sklearn.cluster import KMeans


def train_model(features, n_clusters: int = 5, random_state: int = 42):
    """Treina e retorna o modelo de agrupamento."""
    model = KMeans(n_clusters=n_clusters, random_state=random_state)
    return model.fit(features)
