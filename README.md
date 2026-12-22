# Airbnb market in Barcelona: what the listing data can and cannot say

*Where data and metrics mislead: here, the mean price, and an "occupancy" that the data does not measure.*

![Median price per night and price by property type](images/01_precio_noche.png)

**Question.** For a new host or investor in Barcelona, which neighbourhood, property type
and price does the data support?

**Result.** 19,738 listings (Inside Airbnb, July 2019). The median price is €65 per night;
the mean (€103) is pulled up by premium listings. Entire homes: median €100, private rooms €42.
Price barely relates to reviews (r = −0.024) or to rating (r = −0.038). In a sensitivity check
of the investment score, only la Dreta de l'Eixample stays first in every version.

**Data quality.** Price stored as text ("$130.00"); 20–24 % missing values in fees, reviews and
ratings; 95 listings above the 99.5th percentile removed. I re-ran the notebook end to end in
December 2026, and two figures in this README were corrected. A later Power BI dashboard used
prices estimated by a model; I rebuilt it with real prices and kept both versions as a data quality case.

**How.** Python, pandas, matplotlib. Notebook: `notebooks/airbnb_barcelona_analysis.ipynb`.

*Master's course project (VIU, April 2026). Full version in Spanish below.*

---

# Versión en español

*Dónde engañan los datos y las métricas: aquí, el precio medio y una "ocupación" que los datos no miden.*

Proyecto académico del Máster en Data Analytics (VIU), abril 2026.

## Pregunta de negocio

Un anfitrión o inversor nuevo en Barcelona tiene que decidir dónde, qué tipo de alojamiento
y a qué precio. ¿Qué respaldan los datos públicos de anuncios?

1. ¿Cuál es el precio típico de un alojamiento en Barcelona?
2. ¿Qué barrios concentran los precios más altos y más bajos?
3. ¿Qué tipo de propiedad es más rentable por noche?
4. ¿Dónde está la mayor demanda real?
5. ¿Cuáles son los mejores barrios para invertir?
6. ¿Qué política de cancelación predomina y cómo se relaciona con el precio?
7. ¿En qué dimensiones de calidad destaca el mercado?

## Resultado

1. **El precio mediano es 65 EUR/noche; la media sube a 103 EUR.** La diferencia del 58 % evidencia el efecto de los listings premium. La mediana es la referencia correcta para fijar precio.
2. **El barrio marca grandes diferencias de precio.** El barrio más caro (la Dreta de l'Eixample, 120 EUR) cuesta un **700 % más** que el más barato (Can Peguera, 15 EUR).
3. **El apartamento entero es el tipo más rentable por noche:** 100 EUR de mediana frente a 42 EUR de la habitación privada (+138 %).
4. **Precio alto no implica más reviews** (las reviews se usan como aproximación a las reservas). La correlación precio-reviews es de **−0,024**, prácticamente nula.
5. **Precio alto no implica mejor valoración.** La correlación precio-rating es de **−0,038**.
6. **La política Estricta (14 días con periodo de gracia) domina** con el 50,2 % de los listings; solo el 24,3 % opta por Flexible.
7. **Los tres barrios con mejor Score de Inversión** son la Dreta de l'Eixample, la Sagrada Família y la Vila de Gràcia: combinan precio alto, muchas reviews y poca disponibilidad en el calendario.
8. **Solo la Dreta de l'Eixample sale primera en todas las versiones del Score** (ver *Calidad del dato*). La Sagrada Família y la Vila de Gràcia siguen en el top 5 en todas; el Raval y el Poble Sec, no.

### Recomendación

Para un anfitrión o inversor nuevo. Las filas marcadas como *hipótesis* o *criterio* no se comprobaron con estos datos.

| Decisión | Recomendación | Respaldo en los datos |
|---|---|---|
| Barrio | la Dreta de l'Eixample; después, la Sagrada Família o la Vila de Gràcia | Primeros en las tres versiones del Score (original, sin precio y con demanda por anuncio) |
| Tipo de propiedad | Apartamento entero | +138 % vs habitación privada |
| Precio de lanzamiento | *Criterio:* mediana del barrio | Referencia de mercado; no se midió su efecto en las reservas |
| Política de cancelación | *Hipótesis:* Moderada | No comprobado: el dataset no tiene datos de conversión |
| Prioridad de gestión | *Hipótesis:* limpieza y comunicación | No comprobado: no se midió el efecto de cada dimensión sobre el rating |
| Meta de ingresos | ≈ mediana del barrio top | Estimación conservadora del modelo |

## Cómo lo hice

- **Fuente:** Inside Airbnb · scrape de Barcelona (julio 2019).
- **Archivo:** `barcelona_listings.csv` (107 columnas, 19 833 listings).
- **Moneda:** EUR (moneda local del país del listing, según la metodología publicada por Inside Airbnb).
- **Distribución de tipos de alojamiento:**

| Tipo | % |
|---|---:|
| Entire home/apt | 47,8 % |
| Private room | 51,2 % |
| Shared room | 1,1 % |

Fuente pública: <http://insideairbnb.com/get-the-data/> · espejo en Kaggle.

**Decisiones analíticas.**

| Decisión | Razón |
|---|---|
| Mediana sobre media | El precio medio (103 EUR) está distorsionado por listings premium frente a la mediana real (65 EUR). |
| Reviews como proxy de demanda | Inside Airbnb no publica datos de ocupación; las reviews son el mejor indicador disponible. |
| Estimación de ingresos: `precio × reviews_per_month × 3,5` | Variante conservadora del modelo de San Francisco (Inside Airbnb). El estándar combina tasa review-a-reserva (×2) y estancia media (×3 noches) → factor ×6. Aquí se aplica ×3,5 para reducir el riesgo de sobrestimar ingresos al carecer de datos reales de ocupación. |
| Score de Inversión normalizado (`MinMaxScaler`) | Combina precio, demanda y ocupación en una métrica única comparable entre barrios. |

## Calidad del dato: qué se comprobó

| Problema en los datos | Cuánto | Qué se hizo |
|---|---:|---|
| Precio guardado como texto (`"$130.00"`) | todas las filas | Convertido a número |
| Precio por encima del percentil 99,5 (más de 3.000 EUR/noche) | 95 listings | Eliminados |
| Precio cero o vacío | 0 | Se comprobó; no había |
| `cleaning_fee` vacío | 20,5 % | Rellenado con 0 ("sin tarifa") |
| `reviews_per_month` vacío | 23,3 % | Rellenado con 0 ("sin reviews") |
| Puntuaciones de review vacías | 24,4–24,5 % | Se excluyen al calcular medias |

- **Media frente a mediana.** La media (103 EUR) es un 58 % mayor que la mediana (65 EUR):
  los anuncios caros la arrastran. Por eso todos los precios se dan en mediana.
- **Sensibilidad del Score de Inversión.** El Score mezcla precio, demanda (reviews totales del barrio)
  y disponibilidad. Dos de esas señales pueden engañar: el precio favorece a los barrios caros, y las
  reviews totales crecen con el número de anuncios (correlación 0,98 con el tamaño del barrio).
  Lo recalculé de dos formas:

| Barrio (top 5 original) | Score original | Sin precio | Con demanda por anuncio |
|---|---:|---:|---:|
| la Dreta de l'Eixample | 1 | 1 | 1 |
| la Sagrada Família | 2 | 4 | 2 |
| la Vila de Gràcia | 3 | 5 | 5 |
| el Raval | 4 | 2 | 20 |
| el Poble Sec | 5 | 3 | 11 |

  Quitar el precio no cambia el top 5. Lo que sí lo cambia es el tamaño: el Raval y el Poble Sec
  suben por tener muchos anuncios, no por tener más reviews por anuncio.

- **Re-ejecución completa (diciembre 2026).** Al volver a ejecutar el notebook con el archivo original,
  dos cifras de este README no coincidían (habitación privada 51,1 % → 51,2 %; política Estricta
  "más del 50 %" → 50,2 %). Están corregidas.

### Caso: mi dashboard de Power BI usaba precios estimados

En noviembre de 2026 hice un dashboard de Power BI sobre el mismo mercado con datos más recientes
(Inside Airbnb, diciembre de 2025, 18.086 anuncios) y lo publiqué en LinkedIn.

**El problema.** Ese archivo de Inside Airbnb **no incluye precios**. Lo detecté al construir el dashboard.
El dashboard usó precios **estimados por un modelo** (el método no está documentado). Todo lo que
depende del precio, por tanto, no era real.

| Se podía afirmar (no depende del precio) | No se podía afirmar (dependía del precio estimado) |
|---|---|
| 18.086 anuncios | Precio mediano de 138,45 € |
| El 13 % de la oferta está en un solo barrio (2.384 anuncios) | Ingresos medios de 563 € frente a una mediana de 108 € |
| 11 barrios tienen menos de 10 anuncios | Score de inversión (0,66) y ranking de barrios |

**Qué hice.**
1. Añadí una nota de transparencia al post de LinkedIn en lugar de borrarlo.
2. Rehíce el dashboard con la misma estructura y **precios reales**: los datos de julio de 2019 de este
   repositorio, con la misma limpieza que el notebook.
3. Cambié el KPI de ingresos de **media a mediana**: con estos datos la media (434,87 €) es 2,7 veces la mediana.
4. Usé el **Score corregido** (demanda por anuncio; ver la sensibilidad del Score más arriba).
5. Comprobé que los KPI del dashboard coinciden con el notebook: 19.738 anuncios, precio mediano 65 €,
   ingresos (mediana) 162,40 €, mejor score 0,61 (la Dreta de l'Eixample).

**Lo que aprendí.** Antes de calcular un KPI hay que comprobar que la columna de la que sale existe en la fuente.

**Después: dashboard con precios reales (julio 2019)**

<p>
<img src="powerbi/2019_resumen.png" alt="Dashboard corregido: página Resumen" width="100%">
</p>
<p>
<img src="powerbi/2019_barrios.png" alt="Dashboard corregido: página Barrios" width="100%">
</p>

**Antes: versión con precios estimados (diciembre 2025), conservada como registro**

<p>
<img src="powerbi/2025_precios_estimados/01_dashboard_power_bi.png" alt="Dashboard anterior con aviso de precios estimados" width="100%">
</p>
<p>
<img src="powerbi/2025_precios_estimados/02_score_inversion.png" alt="Score de inversión anterior, con aviso" width="49%">
<img src="powerbi/2025_precios_estimados/03_hallazgos.png" alt="Hallazgos anteriores, con aviso" width="49%">
</p>

**Reconstruir el dashboard.**

```bash
python scripts/export_powerbi.py   # crea data/processed/listings_clean.csv y barrio_stats.csv
```

Después, abrir `powerbi/DashboardAirbnbBarcelona_2019.pbit` en Power BI Desktop. La plantilla busca los CSV en
`C:\Users\Usuario\Documents\AirbnbBarcelona\data\processed\`. Si están en otra carpeta, cambiar la ruta en
*Transformar datos → Configuración de origen de datos*.

## Limitaciones

| Limitación | Impacto | Mitigación |
|---|---|---|
| Datos del scrape de 2019 | El mercado y la regulación han evolucionado | Repetir análisis con scrape reciente |
| Sin datos reales de ocupación | Los ingresos son estimaciones del modelo | Calibrar el factor con datos públicos del Ayuntamiento si están disponibles |
| Reviews como proxy de demanda | Sesgo: ~50 % de huéspedes no deja review | Aplicado el factor de corrección estándar (×2) |
| Pesos iguales en el Score de Inversión | Decisión metodológica simplificadora | En producción se ajustarían según objetivo (ingreso vs ocupación) |
| Disponibilidad baja ≠ ocupación | Un calendario bloqueado también da disponibilidad baja | Validar con datos de ocupación reales |

## Cómo reproducirlo

```bash
# 1) Clonar el repositorio
git clone https://github.com/bet1094/airbnb-barcelona-market-analysis.git
cd airbnb-barcelona-market-analysis

# 2) Crear entorno virtual
python -m venv .venv
source .venv/bin/activate          # Linux/Mac
# .venv\Scripts\activate           # Windows
pip install -r requirements.txt

# 3) Descargar el dataset desde Inside Airbnb
# http://insideairbnb.com/get-the-data/
# Guardar el archivo como data/barcelona_listings.csv.zip

# 4) Ejecutar el notebook
jupyter lab notebooks/airbnb_barcelona_analysis.ipynb
# Los gráficos se guardan en images/
```

> El notebook funciona en local y en Google Colab (en Colab, subir el archivo a `/content/`).
>
> **Comprobado (2026-12-19):** ejecutado de principio a fin en local; salen las cifras de este README.
> Archivo usado: `barcelona_listings.csv.zip`, scrape `20190710134514` de Inside Airbnb,
> SHA-256 `6751b5c2d77986450c0bf7b34f35bf536700bd281f67e10938b274e079105a58`.

## Archivos

```
notebooks/airbnb_barcelona_analysis.ipynb   el análisis completo
images/                                     gráficos que genera el notebook
powerbi/DashboardAirbnbBarcelona_2019.pbit  plantilla del dashboard de Power BI (sin datos)
powerbi/2019_*.png                          capturas del dashboard corregido
powerbi/2025_precios_estimados/             versión anterior con precios estimados, marcada
scripts/export_powerbi.py                   genera los dos CSV que lee el dashboard
requirements.txt                            dependencias de Python
```

Los datos no se incluyen: ver *Cómo reproducirlo*.

## Referencias

- **Inside Airbnb** — *Get the Data* y *Data Assumptions*: <http://insideairbnb.com/get-the-data/>
- Cox, M. & Slee, T. (2016). *How Airbnb's data hid the facts in New York City*. Inside Airbnb.
- Wachsmuth, D. & Weisler, A. (2018). *Airbnb and the rent gap: Gentrification through the sharing economy*. Environment and Planning A.
- Plataforma de datos abiertos del Ajuntament de Barcelona: <https://opendata-ajuntament.barcelona.cat/>

## Autora

Betzabeth Querales · Data Quality / Validación de datos · Máster en Data Analytics (VIU) · [LinkedIn](https://www.linkedin.com/in/betzabeth-querales)

## Licencia

Este repositorio se publica bajo licencia MIT (ver `LICENSE`). Los datos de Inside Airbnb se distribuyen bajo licencia Creative Commons CC0 1.0 Universal.
