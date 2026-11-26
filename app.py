import streamlit as st
from modules.weather_api import find_cities, get_forecast
from modules.data_processor import forecast_to_dataframe, summarize, filter_by_hours

st.set_page_config(page_title="Weather Dashboard", layout="wide")
st.title("⛅ Weather Dashboard")

city = st.text_input("Enter a city name:")

if city:
    results = find_cities(city)
    if not results:
        st.warning("No city found!")
    else:
        
        city_names = [f"{r["name"]}, {r.get("country", "")}, {r.get("admin1", "")}" for r in results]
        # city_names.insert(0, "choose a city")
        choice = st.selectbox("Choose a city:", city_names)
        selected = results[city_names.index(choice)]

        forecast = get_forecast(selected["latitude"], selected["longitude"])
        df = forecast_to_dataframe(forecast)
        summary = summarize(df)

        st.subheader(f"Forcast for {selected["name"]}, {selected.get("country", "")}")

        col1, col2, col3 = st.columns(3)
        col1.metric("Min Temperature", f"{summary["min_temp"]:.1f} ℃")
        col2.metric("Max Temperature", f"{summary["max_temp"]:.1f} ℃")
        col3.metric("Mean Temperature", f"{summary["mean_temp"]:.1f} ℃")

        start_hour, end_hour = st.slider(
            "Hour Range",
            min_value=0,
            max_value=23,
            value=(0, 23),
            step=1
        )

        filtered_df = filter_by_hours(df, start_hour, end_hour)


        st.subheader("Hourly Data")
        st.dataframe(filtered_df)

        chart_df = filtered_df.set_index("time")
        st.line_chart(chart_df[["temperature_2m"]])


