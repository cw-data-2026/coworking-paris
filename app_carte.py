# Carte des coworkings de Paris avec Streamlit et Folium
# Lancer avec : streamlit run app_carte.py

import pandas as pd
import folium
import streamlit as st
from streamlit_folium import st_folium

st.title("Les espaces de coworking à Paris")

df = pd.read_csv("coworking_geo.csv", sep=";", encoding="utf-8-sig")
st.write(str(len(df)) + " coworkings dans le fichier")

# La carte est centrée sur Paris
carte = folium.Map(location=[48.8566, 2.3522], zoom_start=12)

# Un marker par coworking
for i in range(len(df)):
    texte = ("<b>" + df["Nom"][i] + "</b><br>"
             + df["Rue"][i] + ", " + str(df["Code postal"][i]) + "<br>"
             + "Tél : " + df["Téléphone"][i])
    folium.Marker(
        location=[df["Latitude"][i], df["Longitude"][i]],
        popup=folium.Popup(texte, max_width=250),   # s'affiche au clic
        tooltip=df["Nom"][i],                       # s'affiche au survol
        icon=folium.Icon(color="blue", icon="briefcase", prefix="fa"),
    ).add_to(carte)

st_folium(carte, width=800, height=600)

st.subheader("Le tableau")
st.dataframe(df[["Nom", "Rue", "Code postal", "Téléphone", "Latitude", "Longitude"]])
