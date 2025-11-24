import streamlit as st
import requests
import pandas as pd

def set_background_image_url(url):
    page_bg_img = f"""
    <style>
    [data-testid="stAppViewContainer"] {{
    background-image: url("{url}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
    }}
    [data-testid="stHeader"] {{
    background-color: rgba(0,0,0,0); /* Optional: Makes header transparent */
    }}
    </style>
    """
    st.markdown(page_bg_img, unsafe_allow_html=True)

image_url = "https://images.pexels.com/photos/417045/pexels-photo-417045.jpeg" # Replace with your image URL
set_background_image_url(image_url)
# resp = requests.get('https://api.open-meteo.com/v1/forecast?latitude=6.9355&longitude=79.8487&daily=temperature_2m_max,temperature_2m_min,apparent_temperature_max,apparent_temperature_min,wind_speed_10m_max,wind_gusts_10m_max,precipitation_probability_max,precipitation_sum,precipitation_hours&current=temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation&timezone=auto')
# value = resp.json()

st.title("Dinsara's Weather Station")
# st.metric("Temperature", 30)

Locations = {
    "Colombo":("LK", 6.927079, 79.861244),
    "Kandy":("LK", 7.284440, 80.637466),
    "Galle":("LK", 6.040200, 80.220642),
    "Nuwara Eliya":("LK", 6.968610, 80.783943),
    "Tokyo":("JP", 35.6764, 139.6500),
    "Beijing":("CN", 39.9075, 116.3972),
    "Delhi":("IN", 28.6519, 77.2315),
    "Moscow":("RN", 55.7522, 37.6156),
    "Canberra":("AU", -35.2835, 149.1281),
    "Dubai":("AE", 25.0772, 55.3093),
    "Rio de Janeiro":("BR", -22.9064, -43.1822),
    "Paris":("FR", 48.8534, 2.3488),
    "London":("GB", 51.5085, -0.1257),
    "Washington":("US", 38.8951, -77.0364)
}
option = st.sidebar.selectbox(
    "Select your location",list(Locations.keys())
)

Lat = Locations[option][1]
Long = Locations[option][2]
# Lat, Long = option
resp = requests.get(f'https://api.open-meteo.com/v1/forecast?latitude={Lat}&longitude={Long}&daily=temperature_2m_max,temperature_2m_min,apparent_temperature_max,apparent_temperature_min,wind_speed_10m_max,wind_gusts_10m_max,precipitation_probability_max,precipitation_sum,precipitation_hours&current=temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation&timezone=auto')
value = resp.json()
st.write("You selected:", option)

col1,col2,col3,col4,col5=st.columns(5)
with col1:
    st.metric("Temperature", value["current"]["temperature_2m"])
with col2:
    st.metric("Precipitation", value["current"]["precipitation"])
with col3:
    st.metric("Humidity", value["current"]["relative_humidity_2m"])
with col4:
    st.metric("Wind Speed", value["current"]["wind_speed_10m"])

# resp2 = requests.get("https://api.open-meteo.com/v1/forecast?latitude=6.9355&longitude=79.8487&daily=temperature_2m_max,weather_code")
#value2 = resp2.json()
#n=0
# weather_c = value2["daily"]['weather_code'][n]
temp = value["current"]["temperature_2m"]
prec = value["current"]["precipitation"]
humid = value["current"]["relative_humidity_2m"]
wind = value["current"]["wind_speed_10m"]
import streamlit as st
page_bg_img = '''
<style>
body {
   background-image: url("{url_bg}");
   background-size: cover;
}
</style>
'''
st.markdown(page_bg_img,unsafe_allow_html=True)
if temp > 30 or prec == 0.0:
    url_bg="sun.png"
elif prec > 0:
    st.image("Rain.png")
elif humid > 90:
    st.image("Cloudy")
elif wind > 9.1:
    st.image("Wind.png")
elif wind > 10.7:
    st.image("disaster.png")


df = pd.DataFrame(value ["daily"]["temperature_2m_max"], value["daily"]["time"])
st.line_chart(df)

st.video ("https://youtu.be/D1qV5PsDoQw?si=Q6eceIufZnhIUsgj")
# if weather_c == 95 or 96 or 99 or 66 or 67 or 61 or 63 or 65 or 56 or 57 or 51 or 53 or 55:
#     image_r = "Rain.png"

# elif weather_c == 0 or 1 or 2 or 3:
#     image_s = "sun.png"

# elif weather_c == 45 or 48:
#     image_c = "Cloudy.png"


