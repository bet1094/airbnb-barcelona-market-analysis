# Análisis del Mercado Airbnb en Barcelona

> Proyecto académico · Máster en Data Analytics · **VIU – Universidad Internacional de Valencia** · Abril 2026

Análisis exploratorio del mercado de alquileres de corta estancia en Barcelona a partir de datos públicos de **Inside Airbnb** (19 738 listings). El proyecto traduce datos crudos en **insights accionables** para anfitriones e inversores: precio justo de mercado, barrios con mayor potencial de inversión, tipos de propiedad más rentables y dimensiones de calidad que más impactan en la valoración.

---

## Tabla de contenido

1. [Contexto y objetivo](#contexto-y-objetivo)
2. [Preguntas de negocio](#preguntas-de-negocio)
3. [Datos](#datos)
4. [Metodología](#metodología)
5. [Hallazgos clave](#hallazgos-clave)
6. [Recomendación ejecutiva](#recomendación-ejecutiva)
7. [Limitaciones](#limitaciones)
8. [Cómo reproducirlo](#cómo-reproducirlo)
9. [Referencias](#referencias)

---

## Contexto y objetivo

Barcelona es uno de los mercados turísticos más activos de Europa y, al mismo tiempo, uno de los más regulados en alojamientos de corta estancia. Decisiones como elegir barrio, tipo de propiedad, precio inicial o política de cancelación tienen un impacto económico directo y son frecuentemente tomadas con intuición en lugar de datos.

Este análisis persigue convertir **19 738 listings reales** en respuestas concretas a las preguntas que se hace un anfitrión nuevo o un inversor: dónde, qué, a qué precio, con qué expectativa de ingreso.

---

## Preguntas de negocio

1. ¿Cuál es el precio típico de un alojamiento en Barcelona?
2. ¿Qué barrios concentran los precios más altos y más bajos?
3. ¿Qué tipo de propiedad es más rentable por noche?
4. ¿Dónde está la mayor demanda real?
5. ¿Cuáles son los mejores barrios para invertir?
6. ¿Qué política de cancelación predomina y cómo se relaciona con el precio?
7. ¿En qué dimensiones de calidad destaca el mercado?

---

## Datos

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

---

## Metodología

### Limpieza

- Conversión de `price` y `cleaning_fee` de texto (`"$130.00"`) a numérico.
- Eliminación de listings con precio cero o nulo (inactivos).
- Filtrado del percentil 99,5 superior para excluir outliers extremos sin recortar el mercado premium legítimo.
- Imputación de nulos a 0 en `reviews_per_month` y `cleaning_fee` (significado: "sin reviews" / "sin tarifa").

Resultado: **19 738 listings limpios** (pérdida del 0,5 %).

### Decisiones analíticas

| Decisión | Razón |
|---|---|
| Mediana sobre media | El precio medio (103 EUR) está distorsionado por listings premium frente a la mediana real (65 EUR). |
| Reviews como proxy de demanda | Inside Airbnb no publica datos de ocupación; las reviews son el mejor indicador disponible. |
| Estimación de ingresos: `precio × reviews_per_month × 3,5` | Variante conservadora del modelo de San Francisco (Inside Airbnb). El estándar combina tasa review-a-reserva (×2) y estancia media (×3 noches) → factor ×6. Aquí se aplica ×3,5 para reducir el riesgo de sobrestimar ingresos al carecer de datos reales de ocupación. |
| Score de Inversión normalizado (`MinMaxScaler`) | Combina precio, demanda y ocupación en una métrica única comparable entre barrios. |

---

## Hallazgos clave

1. **El precio mediano es 65 EUR/noche; la media sube a 103 EUR.** La diferencia del 58 % evidencia el efecto de los listings premium. La mediana es la referencia correcta para fijar precio.
2. **El barrio marca grandes diferencias de precio.** El barrio más caro (la Dreta de l'Eixample, 120 EUR) cuesta un **700 % más** que el más barato (Can Peguera, 15 EUR).
3. **El apartamento entero es el tipo más rentable por noche:** 100 EUR de mediana frente a 42 EUR de la habitación privada (+138 %).
4. **Precio alto NO implica más reservas.** La correlación precio-reviews es de **−0,024**, prácticamente nula.
5. **Precio alto NO implica mejor valoración.** La correlación precio-rating es de **−0,038**. La calidad percibida depende de gestión, no de precio.
6. **La política Estricta (14 días con periodo de gracia) domina** con el 50,2 % de los listings; solo el 24,3 % opta por Flexible.
7. **Los tres barrios con mejor Score de Inversión** son la Dreta de l'Eixample, la Sagrada Família y la Vila de Gràcia — combinan precio competitivo, demanda real y alta ocupación.

---

## Recomendación ejecutiva

Para un anfitrión o inversor nuevo en el mercado Airbnb de Barcelona:

| Decisión | Recomendación basada en datos | Indicador de soporte |
|---|---|---|
| Barrio | la Dreta de l'Eixample o la Sagrada Família | Score de Inversión más alto |
| Tipo de propiedad | Apartamento entero | +138 % vs habitación privada |
| Precio de lanzamiento | Mediana del barrio | Evita sobreprecio inicial |
| Política de cancelación | *Hipótesis:* Moderada | No comprobado: el dataset no tiene datos de conversión |
| Prioridad de gestión | *Hipótesis:* limpieza y comunicación | No comprobado: no se midió el efecto de cada dimensión sobre el rating |
| Meta de ingresos | ≈ mediana del barrio top | Estimación conservadora del modelo |

---

## Limitaciones

| Limitación | Impacto | Mitigación |
|---|---|---|
| Datos del scrape de 2019 | El mercado y la regulación han evolucionado | Repetir análisis con scrape reciente |
| Sin datos reales de ocupación | Los ingresos son estimaciones del modelo | Calibrar el factor con datos públicos del Ayuntamiento si están disponibles |
| Reviews como proxy de demanda | Sesgo: ~50 % de huéspedes no deja review | Aplicado el factor de corrección estándar (×2) |
| Pesos iguales en el Score de Inversión | Decisión metodológica simplificadora | En producción se ajustarían según objetivo (ingreso vs ocupación) |
| El Score incluye el precio | Favorece a los barrios caros: no es independiente del hallazgo de precio | Calcular el Score sin el precio y comparar |
| Disponibilidad baja ≠ ocupación | Un calendario bloqueado también da disponibilidad baja | Validar con datos de ocupación reales |

---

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

---

## Referencias

- **Inside Airbnb** — *Get the Data* y *Data Assumptions*: <http://insideairbnb.com/get-the-data/>
- Cox, M. & Slee, T. (2016). *How Airbnb's data hid the facts in New York City*. Inside Airbnb.
- Wachsmuth, D. & Weisler, A. (2018). *Airbnb and the rent gap: Gentrification through the sharing economy*. Environment and Planning A.
- Plataforma de datos abiertos del Ajuntament de Barcelona: <https://opendata-ajuntament.barcelona.cat/>

---

## Autora

**Betzabeth Querales** · Data Quality / Validación de datos · Máster en Data Analytics (VIU) · [LinkedIn](https://www.linkedin.com/in/betzabeth-querales)

## Licencia

Este repositorio se publica bajo licencia MIT (ver `LICENSE`). Los datos de Inside Airbnb se distribuyen bajo licencia Creative Commons CC0 1.0 Universal.
