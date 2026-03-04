import streamlit as st
import pandas as pd
import time

st.title("AnalyticsEngine - Column Database Simulation")

# Initialize column families
if "user_data" not in st.session_state:
    st.session_state.user_data = {}

if "geo_data" not in st.session_state:
    st.session_state.geo_data = {}

if "metrics_data" not in st.session_state:
    st.session_state.metrics_data = {}

# ---------------------------
# SIDEBAR INSERT FORM
# ---------------------------

st.sidebar.header("Insert New Record")

user_id = st.sidebar.text_input("User ID")
name = st.sidebar.text_input("Name")
ip = st.sidebar.text_input("IP Address")
city = st.sidebar.text_input("City")
clicks = st.sidebar.number_input("Clicks", 0)
ad_spend = st.sidebar.number_input("Ad Spend", 0)

if st.sidebar.button("Insert Record"):

    st.session_state.user_data[user_id] = {
        "Name": name,
        "IP": ip
    }

    st.session_state.geo_data[user_id] = {
        "City": city
    }

    st.session_state.metrics_data[user_id] = {
        "Clicks": clicks,
        "Ad_Spend": ad_spend
    }

    st.sidebar.success("Record inserted!")

# ---------------------------
# TABS
# ---------------------------

tab1, tab2 = st.tabs(["Column Query", "Analytics"])

# ---------------------------
# QUERY TAB
# ---------------------------

with tab1:

    st.header("Selective Column Query")

    columns = st.multiselect(
        "Select columns to read",
        ["Name", "IP", "City", "Clicks", "Ad_Spend"]
    )

    if st.button("Run Query"):

        start = time.time()

        results = []

        for uid in st.session_state.user_data:

            row = {"UserID": uid}

            if "Name" in columns:
                row["Name"] = st.session_state.user_data[uid]["Name"]

            if "IP" in columns:
                row["IP"] = st.session_state.user_data[uid]["IP"]

            if "City" in columns:
                row["City"] = st.session_state.geo_data[uid]["City"]

            if "Clicks" in columns:
                row["Clicks"] = st.session_state.metrics_data[uid]["Clicks"]

            if "Ad_Spend" in columns:
                row["Ad_Spend"] = st.session_state.metrics_data[uid]["Ad_Spend"]

            results.append(row)

        df = pd.DataFrame(results)

        end = time.time()

        elapsed = (end - start) * 1000

        st.write(df)

        st.info(f"Processing time: {elapsed:.2f} ms")

        ignored = 5 - len(columns)

        st.write(f"Columns ignored: {ignored}")

# ---------------------------
# ANALYTICS TAB
# ---------------------------

with tab2:

    st.header("Advertising Spend by City")

    cities = []
    spends = []

    for uid in st.session_state.geo_data:

        city = st.session_state.geo_data[uid]["City"]
        spend = st.session_state.metrics_data[uid]["Ad_Spend"]

        cities.append(city)
        spends.append(spend)

    if cities:

        df = pd.DataFrame({
            "City": cities,
            "Ad_Spend": spends
        })

        chart = df.groupby("City")["Ad_Spend"].sum()

        st.bar_chart(chart)

        st.write(
        "This chart is extremely fast because the system only reads the "
        "City and Ad_Spend columns instead of the entire dataset."
        )