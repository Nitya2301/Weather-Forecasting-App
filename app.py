import streamlit as st
from weather import get_weather, get_forecast, get_air_quality
from datetime import datetime
import plotly.express as px
import pandas as pd
from location import get_current_city
from background import set_background, get_background

aqi_status = {
    1: "😊 Good",
    2: "🙂 Fair",
    3: "😐 Moderate",
    4: "😷 Poor",
    5: "☠️ Very Poor"
}

from weather import (
    get_weather,
    get_forecast,
    get_hourly_forecast
)

st.set_page_config(
    page_title="Weather Forecast",
    page_icon="🌦️",
    layout="wide"
)

def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

st.markdown(
    set_background("assets/backgrounds/sunny.jpg"),
    unsafe_allow_html=True
)

st.title("🌦️ Weather Forecasting App")

now = datetime.now()

st.markdown(
    f"""
    <div style="
        display:flex;
        align-items:center;
        gap:20px;
        color:white;
        font-size:17px;
        font-weight:500;
        margin-top:-8px;
        margin-bottom:18px;">
        <span>📅 {now.strftime("%A, %d %B %Y")}</span>
        <span style="opacity:0.6;">|</span>
        <span>🕒 {now.strftime("%I:%M %p")}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

if "city" not in st.session_state:
    st.session_state.city = ""

city = st.text_input(
    "Enter City Name",
    value=st.session_state.city
)

col1, col2 = st.columns([1, 1])

with col1:
    search = st.button("🌦 Get Weather", width="stretch")

with col2:
    location = st.button("📍 Use My Location", width="stretch")

if location:
    detected_city = get_current_city()

    if detected_city:
        st.session_state.city = detected_city
        city = detected_city
        search = True
        st.success(f"📍 Detected: {detected_city}")
    else:
        st.error("❌ Unable to detect your location.")

city = st.session_state.city if st.session_state.city else city

if search:

    if city.strip() == "":
        st.warning("Please enter a city name.")

    else:
        weather = get_weather(city)
        forecast = get_forecast(city)
        hourly = get_hourly_forecast(city)

        if weather:

            # Change background according to weather
            bg = get_background(weather["description"])

            st.markdown(
                set_background(bg),
                unsafe_allow_html=True
            )

            air = get_air_quality(
                weather["lat"],
                weather["lon"]
            )

            icon_url = f"https://openweathermap.org/img/wn/{weather['icon']}@2x.png"

# Better Header Section
            with st.container(border=True):

                col1, col2 = st.columns([1,3])

                with col1:
                    st.image(icon_url, width=140)

                with col2:
                    st.subheader(f"📍 {weather['city']}, {weather['country']}")
                    st.title(f"{weather['temperature']} °C")
                    st.write(weather["description"].title())

                    c1,c2,c3=st.columns(3)

                    c1.metric("Feels Like",f"{weather['feels_like']}°C")
                    c2.metric("Wind",f"{weather['wind_speed']} m/s")
                    c3.metric("Humidity",f"{weather['humidity']}%")
          

            # Weather Details
            with st.container(border=True):

                st.subheader("📊 Current Weather")

                col1, col2, col3, col4 = st.columns(4)

                with col1:
                    st.metric("💧 Humidity", f"{weather['humidity']} %")

                with col2:
                    st.metric("🌬 Wind", f"{weather['wind_speed']} m/s")

                with col3:
                    st.metric("📈 Pressure", f"{weather['pressure']} hPa")

                with col4:
                    st.metric("👀 Visibility", f"{weather['visibility']} m")

           

            with st.container(border=True):

                st.subheader("🌅 Sun Information")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("🌅 Sunrise", weather["sunrise"])

                with col2:
                    st.metric("🌇 Sunset", weather["sunset"])

          

            with st.container(border=True):

                st.subheader("🌡 Temperature Range")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("⬇ Minimum", f"{weather['temp_min']} °C")

                with col2:
                    st.metric("⬆ Maximum", f"{weather['temp_max']} °C")


          

            with st.container(border=True):

                st.subheader("🌫 Air Quality")

            if air:

                st.metric(
                    "AQI",
                    air["aqi"],
                    help=aqi_status[air["aqi"]]
                )

                st.success(aqi_status[air["aqi"]])

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("PM2.5", f"{air['pm2_5']} μg/m³")
                    st.metric("PM10", f"{air['pm10']} μg/m³")
                    st.metric("CO", f"{air['co']} μg/m³")

                with col2:
                    st.metric("NO₂", f"{air['no2']} μg/m³")
                    st.metric("O₃", f"{air['o3']} μg/m³")

           

            with st.container(border=True):

                    st.subheader("🕐 Hourly Forecast")

                    cols = st.columns(len(hourly))

                    for i, hour in enumerate(hourly):

                        with cols[i]:

                            with st.container(border=True):

                                icon = f"https://openweathermap.org/img/wn/{hour['icon']}@2x.png"

                                st.markdown(
                                    f"<h5 style='text-align:center'>{hour['time']}</h5>",
                                    unsafe_allow_html=True
                                )

                                st.image(icon, width=50)

                                st.markdown(
                                    f"<h3 style='text-align:center'>{hour['temp']}°C</h3>",
                                    unsafe_allow_html=True
                                )

           

            with st.container(border=True):

                    st.subheader("📅 5-Day Forecast")

                    cols = st.columns(len(forecast), gap="small")

                    for i, day in enumerate(forecast):

                        with cols[i]:

                            with st.container(border=True):

                                icon = f"https://openweathermap.org/img/wn/{day['icon']}@2x.png"

                                st.markdown(
                                    f"<h4 style='text-align:center'>{day['date']}</h4>",
                                    unsafe_allow_html=True,
                                )

                                c1, c2, c3 = st.columns([1,2,1])

                                with c2:
                                    st.image(icon, width=60)

                                st.markdown(
                                    f"<h3 style='text-align:center'>{day['temp']}°C</h3>",
                                    unsafe_allow_html=True,
                                )

                                st.markdown(
                                    f"<p style='text-align:center; color:#f0f0f0;'>{day['description'].title()}</p>",
                                    unsafe_allow_html=True,
                                )

                                st.caption(
                                    f"Humidity: {day['humidity']}%"
                                )

            forecast_df = pd.DataFrame(forecast)

            # Temperature Chart
            temp_fig = px.line(
                forecast_df,
                x="date",
                y="temp",
                markers=True,
                title="🌡 Temperature Forecast"
            )

            # Humidity Chart
            humidity_fig = px.bar(
                forecast_df,
                x="date",
                y="humidity",
                title="💧 Humidity Forecast"
            )

            # Display charts side by side
            temp_fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                xaxis_title="",
                yaxis_title="",
                showlegend=False,
                margin=dict(l=20, r=20, t=50, b=20)
            )

            # Customize Humidity Chart
            humidity_fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                xaxis_title="",
                yaxis_title="",
                showlegend=False,
                margin=dict(l=20, r=20, t=50, b=20)
)

            temp_fig.update_layout(
                xaxis_title="",
                yaxis_title=""
            )

            humidity_fig.update_layout(
                xaxis_title="",
                yaxis_title=""
            )
            with st.container(border=True):

                st.subheader("📈 Weather Trends")

                col1, col2 = st.columns(2)

                with col1:
                    st.plotly_chart(temp_fig, use_container_width=True)

                with col2:
                    st.plotly_chart(humidity_fig, use_container_width=True)
                        
            temp_fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )

            humidity_fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)"
            )

        else:
            st.error("❌ City not found. Please enter a valid city name.")