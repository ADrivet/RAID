# By MiaouGPT

import pandas as pd
import plotly.express as px

# Charge ton CSV
df = pd.read_csv("assignments_with_ravitos_pixelman.csv")

# Convertit les horaires en minutes → minutes depuis 00:00 → en format datetime artificiel
def min_to_dt(m):
    return pd.Timestamp("2023-01-01") + pd.Timedelta(minutes=m)

df["start_dt"] = df["start"].apply(lambda x: min_to_dt(x) if pd.notnull(x) else None)
df["end_dt"]   = df["end"].apply(lambda x: min_to_dt(x) if pd.notnull(x) else None)

# On enlève les "marqueurs instantanés" (start=end) pour éviter des points difficiles à voir
df = df[df["start_dt"] != df["end_dt"]]

# On ordonne les bénévoles par heure de premier évènement → ça donne un affichage clean
vol_order = (
    df.groupby("volunteer_id")["start_dt"]
      .min()
      .sort_values()
      .index
      .tolist()
)

df["volunteer_id"] = pd.Categorical(df["volunteer_id"], categories=vol_order, ordered=True)

# Palette de couleurs personnalisée
color_map = {
    # PBs → bleu clair
    **{p: "#89CFF0" for p in df["location"].unique() if p.startswith("PB")},

    # Ravitos
    "RAV1": "#003f5c",   # bleu foncé
    "RAV2": "#2ca02c",   # vert
    "RAV3": "#d62728",   # rouge

    # Standby (si présent dans ton CSV)
    "RAV3_final": "#d62728",  # même que RAV3
    "RAV2_standby": "#2ca02c",

    # Réserve
    "RESERVE": "#CCCCCC"
}

fig = px.timeline(
    df,
    x_start="start_dt",
    x_end="end_dt",
    y="volunteer_id",
    color="location",
    color_discrete_map=color_map,
    hover_data=["location"],
)

fig.update_yaxes(autorange="reversed")
fig.update_layout(
    title="Planning bénévoles",
    xaxis_title="Heure",
    yaxis_title="Bénévole",
    height=1400,
    hovermode="closest"
)
fig.update_layout(
    xaxis=dict(
        rangeslider_visible=True
    )
)

fig.show()