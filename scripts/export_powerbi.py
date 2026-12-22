"""Generate the two CSV files read by powerbi/DashboardAirbnbBarcelona_2019.pbit.

Usage (from the repository root):
    python scripts/export_powerbi.py

Reads data/barcelona_listings.csv.zip (Inside Airbnb, July 2019) and writes:
    data/processed/listings_clean.csv   one row per listing, 86 columns in the order the
                                        dashboard expects (13 of them do not exist in the
                                        2019 file and are left empty; no visual uses them)
    data/processed/barrio_stats.csv     one row per neighbourhood, with the Investment Score

The cleaning is the same as in the notebook (price as number, price > 0, price <= p99.5).
The Investment Score is the corrected version from the notebook's sensitivity check:
demand is total reviews per listing, not total reviews (which mostly measures how many
listings a neighbourhood has).
"""
from pathlib import Path

import pandas as pd
from sklearn.preprocessing import MinMaxScaler

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "barcelona_listings.csv.zip"
OUT = ROOT / "data" / "processed"

# Column order of the listings_clean table in the Power BI model (86 columns).
LISTINGS_COLUMNS = """id listing_url scrape_id last_scraped source name description neighborhood_overview
picture_url host_id host_url host_profile_id host_profile_url host_name host_since
hosts_time_as_user_years hosts_time_as_user_months hosts_time_as_host_years hosts_time_as_host_months
host_location host_about host_response_time host_response_rate host_acceptance_rate host_is_superhost
host_thumbnail_url host_picture_url host_neighbourhood host_listings_count host_total_listings_count
host_verifications host_has_profile_pic host_identity_verified neighbourhood neighbourhood_cleansed
neighbourhood_group_cleansed latitude longitude property_type room_type accommodates bathrooms
bathrooms_text bedrooms beds amenities price minimum_nights maximum_nights minimum_minimum_nights
maximum_minimum_nights minimum_maximum_nights maximum_maximum_nights minimum_nights_avg_ntm
maximum_nights_avg_ntm calendar_updated has_availability availability_30 availability_60 availability_90
availability_365 calendar_last_scraped number_of_reviews number_of_reviews_ltm number_of_reviews_l30d
availability_eoy number_of_reviews_ly estimated_occupancy_l365d estimated_revenue_l365d first_review
last_review review_scores_rating review_scores_accuracy review_scores_cleanliness review_scores_checkin
review_scores_communication review_scores_location review_scores_value license instant_bookable
calculated_host_listings_count calculated_host_listings_count_entire_homes
calculated_host_listings_count_private_rooms calculated_host_listings_count_shared_rooms
reviews_per_month ingresos_estimados_mes""".split()

INTEGER_COLUMNS = """id scrape_id host_id host_profile_id hosts_time_as_user_years hosts_time_as_user_months
hosts_time_as_host_years hosts_time_as_host_months host_listings_count host_total_listings_count
accommodates bedrooms beds minimum_nights maximum_nights minimum_minimum_nights maximum_minimum_nights
minimum_maximum_nights maximum_maximum_nights availability_30 availability_60 availability_90
availability_365 number_of_reviews number_of_reviews_ltm number_of_reviews_l30d availability_eoy
number_of_reviews_ly estimated_occupancy_l365d calculated_host_listings_count
calculated_host_listings_count_entire_homes calculated_host_listings_count_private_rooms
calculated_host_listings_count_shared_rooms""".split()

BARRIO_COLUMNS = ["neighbourhood_cleansed", "precio_mediano", "demanda", "disponibilidad_media",
                  "num_listings", "ingresos_medios", "precio_norm", "demanda_norm",
                  "ocupacion_norm", "score_inversion"]

df = pd.read_csv(SRC, low_memory=False)

# Same cleaning as the notebook
d = df.copy()
d["price"] = pd.to_numeric(d["price"].str.replace("$", "", regex=False).str.replace(",", ""), errors="coerce")
d = d[d["price"] > 0].dropna(subset=["price"])
d = d[d["price"] <= d["price"].quantile(0.995)]
d["reviews_per_month"] = d["reviews_per_month"].fillna(0)
d["ingresos_estimados_mes"] = d["price"] * d["reviews_per_month"] * 3.5

listings = pd.DataFrame({c: d[c] if c in d.columns else pd.Series([None] * len(d), index=d.index)
                         for c in LISTINGS_COLUMNS})
for c in INTEGER_COLUMNS:
    listings[c] = pd.to_numeric(listings[c], errors="coerce").round().astype("Int64")

b = d.groupby("neighbourhood_cleansed").agg(
    precio_mediano=("price", "median"),
    demanda=("number_of_reviews", "sum"),
    disponibilidad_media=("availability_365", "mean"),
    num_listings=("id", "count"),
    ingresos_medios=("ingresos_estimados_mes", "median"),
).reset_index()
scale = MinMaxScaler()
b["precio_norm"] = scale.fit_transform(b[["precio_mediano"]])
b["demanda_norm"] = scale.fit_transform((b["demanda"] / b["num_listings"]).to_frame())
b["ocupacion_norm"] = 1 - scale.fit_transform(b[["disponibilidad_media"]])
b["score_inversion"] = (b["precio_norm"] + b["demanda_norm"] + b["ocupacion_norm"]) / 3
b = b[BARRIO_COLUMNS].sort_values("score_inversion", ascending=False)

OUT.mkdir(parents=True, exist_ok=True)
listings.to_csv(OUT / "listings_clean.csv", index=False, encoding="utf-8")
b.to_csv(OUT / "barrio_stats.csv", index=False, encoding="utf-8")

print(f"listings_clean.csv: {len(listings):,} rows, {listings.shape[1]} columns")
print(f"barrio_stats.csv:   {len(b)} neighbourhoods")
print(f"Expected KPIs: median price {d['price'].median():.2f} EUR | "
      f"median income {d['ingresos_estimados_mes'].median():.2f} EUR | best score {b['score_inversion'].max():.2f}")
