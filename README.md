# Determinantes del Valor Intrínseco de Bitcoin
## Un Estudio Empírico para el Período 2012–2024

**Autor:** José Manuel Andrade Cuadra  
**Institución:** Universidad Católica Andrés Bello — Maestría en Economía Aplicada  
**Tutor:** [Por definir]  
**Última actualización:** Abril 2026

---

## Pregunta de Investigación

¿Cuáles son los factores determinantes del valor intrínseco de Bitcoin (BTC) durante el período 2012–2024?

## Hipótesis Central

El valor intrínseco de Bitcoin está determinado por una combinación de factores macroeconómicos, su oferta limitada y su adopción como reserva de valor; mientras que su función como medio de pago tiene un impacto menor en su valoración.

---

## Estructura del Repositorio

```
btc-thesis/
├── data/
│   ├── raw/              # Archivos originales sin modificar
│   └── processed/        # Panel construido, series extendidas
│       ├── panel_2012_2024.csv     # 4,741 obs diarias · 7 variables
│       └── panel_monthly.csv      # 156 obs mensuales
├── src/                  # Scripts Python reproducibles
│   ├── 01_data_pipeline.py        # Construcción del panel
│   ├── 02_descriptive_stats.py    # Estadísticas descriptivas
│   ├── 03_garch.py                # Modelo GARCH(1,1) — volatilidad
│   ├── 04_var_vecm.py             # VAR / VECM — relaciones dinámicas
│   ├── 05_ml_models.py            # Random Forest + LSTM
│   └── 06_correlation.py          # Correlaciones dinámicas y cópulas
├── R/
│   └── robustness_checks.R        # Pruebas de robustez (urca, vars)
├── notebooks/
│   └── EDA.ipynb                  # Análisis exploratorio interactivo
├── output/
│   ├── tables/                    # Tablas LaTeX/CSV para el documento
│   ├── figures/                   # Gráficos exportados
│   └── models/                    # Modelos serializados (.pkl, .h5)
├── docs/
│   └── thesis_draft.md            # Borrador del documento final
├── requirements.txt
└── README.md
```

## Variables del Panel

| Variable    | Descripción                        | Fuente          | Frecuencia |
|-------------|------------------------------------|-----------------|------------|
| BTC_USD     | Precio de cierre Bitcoin (USD)     | CMC / Yahoo Fin | Diaria     |
| Gold        | Oro COMEX (USD/oz)                 | Yahoo Finance   | Diaria     |
| Oil_WTI     | Petróleo WTI (USD/bbl)             | Yahoo Finance   | Diaria     |
| DXY         | Índice Dólar (ICE)                 | Yahoo Finance   | Diaria     |
| DJI         | Dow Jones Industrial Average       | Yahoo Finance   | Diaria     |
| Rate_10yr   | Tasa del Tesoro 10 años (%)        | FRED            | Diaria     |
| CPI         | Índice de Precios al Consumidor    | BLS / FRED      | Mensual    |

## Modelos Econométricos

- **GARCH(1,1)** — Volatilidad condicional del precio de BTC
- **VAR** — Relaciones dinámicas multivariadas
- **VECM** — Relaciones de cointegración de largo plazo
- **Random Forest** — Importancia de variables (ML)
- **LSTM** — Predicción de series de tiempo (Deep Learning)

## Instalación

```bash
git clone https://github.com/jxa1073/btc-thesis.git
cd btc-thesis
pip install -r requirements.txt
python src/01_data_pipeline.py
```

## Cómo Reproducir

```bash
python src/02_descriptive_stats.py   # → output/tables/
python src/03_garch.py               # → output/models/ + output/figures/
python src/04_var_vecm.py
python src/05_ml_models.py
Rscript R/robustness_checks.R
```
# ucab-bitcoin-intrinsic-value
