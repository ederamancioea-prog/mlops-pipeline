import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler


def load_data(filepath: str) -> np.ndarray:
    """Carrega as colunas lat e lng do CSV como uma matriz (n, 2)."""
    return pd.read_csv(filepath)[["lat", "lng"]].to_numpy()


def prepare_features(points: np.ndarray):
    """Normaliza os pontos e retorna os dados e o scaler ajustado."""
    scaler = StandardScaler()
    return scaler.fit_transform(points), scaler
