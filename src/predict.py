from geopy.distance import geodesic


def predict(model, scaler, lat: float, lng: float) -> dict:
    """Classifica o ponto e mede a distância geodésica ao centro do grupo."""
    point = scaler.transform([[lat, lng]])
    cluster = int(model.predict(point)[0])
    centroid = scaler.inverse_transform([model.cluster_centers_[cluster]])[0]
    return {
        "cluster": cluster,
        "distance_km": round(geodesic((lat, lng), tuple(centroid)).km, 4),
    }
