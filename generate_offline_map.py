import folium
import pandas as pd

# Load farms data
farms = pd.read_csv("data/farms.csv")

# Create a folium map centered on the farms (average location)
center_lat = farms['latitude'].mean()
center_lon = farms['longitude'].mean()
m = folium.Map(location=[center_lat, center_lon], zoom_start=12, tiles=None)

# Add a tile layer
folium.TileLayer('openstreetmap').add_to(m)

# Add farms as markers
for _, farm in farms.iterrows():
    color = 'red' if farm['disease_detected'] == 'Yes' else 'green'
    folium.Marker(
        location=[farm['latitude'], farm['longitude']],
        popup=f"Farm ID: {farm['farm_id']}<br>Disease Detected: {farm['disease_detected']}",
        icon=folium.Icon(color=color)
    ).add_to(m)

# Add layer control
folium.LayerControl().add_to(m)

# Save as offline HTML
m.save("static/offline_map.html")

print("Offline HTML map generated with farms data and saved to static/offline_map.html")