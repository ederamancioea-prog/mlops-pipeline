from sklearn.metrics import silhouette_score


def evaluate_model(model, features) -> dict:
    """Calcula as métricas do modelo treinado."""
    return {
        "inertia": round(float(model.inertia_), 4),
        "silhouette_score": round(float(silhouette_score(features, model.labels_)), 4),
        "n_clusters": int(model.n_clusters),
    }
