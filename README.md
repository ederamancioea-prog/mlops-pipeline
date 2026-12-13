# Pipeline de ML para regiões de entrega
## MLops
Exercício de modularização de um pipeline KMeans com dados sintéticos. Os módulos em `src` carregam e normalizam dados, treinam e avaliam o modelo e classificam um ponto.

No terminal, dentro desta pasta:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python generate_data.py
python main.py
```

## Estrutura

```
mlops-pipeline/
├── data/
│   └── raw/
│       └── points.csv       # gerado pelo generate_data.py
├── src/
│   ├── data.py              # carregamento e preparação dos dados
│   ├── train.py             # treinamento do modelo
│   ├── evaluate.py          # avaliação do modelo
│   └── predict.py           # predição
├── outputs/
│   └── metrics.json         # gerado pelo main.py
├── generate_data.py
├── main.py
└── requirements.txt
```

O resultado é salvo em `outputs/metrics.json`. Os dados são sintéticos, gerados com semente 42; não representam entregas reais.
