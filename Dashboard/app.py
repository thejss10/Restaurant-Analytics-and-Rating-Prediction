
import os
import joblib
import streamlit as st
import pandas as pd
import plotly.express as px


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Restaurant Intelligence | Analytics",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background-color: #171715;
    color: #F1EBDD;
}

.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 3rem !important;
    max-width: 1500px;
}

/* Header spacing */

header[data-testid="stHeader"] {
    background: transparent;
    height: 2.5rem;
}

/* Typography */

h1, h2, h3 {
    color: #F1EBDD !important;
    letter-spacing: -0.5px;
}

h1 {
    font-size: 2.2rem !important;
    font-weight: 700 !important;
}

h2 {
    font-size: 1.45rem !important;
    font-weight: 650 !important;
}

h3 {
    font-size: 1.1rem !important;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #201F1C;
    border-right: 1px solid #393733;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #F1EBDD !important;
}

/* Metric cards */

[data-testid="stMetric"] {
    background-color: #242321;
    padding: 19px;
    border-radius: 8px;
    border: 1px solid #393733;
}

[data-testid="stMetricLabel"] {
    color: #C7BDA9 !important;
}

[data-testid="stMetricValue"] {
    color: #F1EBDD !important;
}

/* Input fields */

.stTextInput input,
.stNumberInput input {
    border-radius: 6px;
}

/* Buttons */

.stButton button,
.stDownloadButton button {
    border-radius: 6px;
    font-weight: 600;
}

/* Dividers */

hr {
    border-color: #393733;
}

/* Dataframes */

[data-testid="stDataFrame"] {
    border: 1px solid #393733;
    border-radius: 8px;
}

/* Captions */

.stCaption {
    color: #AAA397;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. COLOUR PALETTE
# =====================================================

CHARCOAL = "#171715"
CARD = "#242321"
IVORY = "#F1EBDD"
TERRACOTTA = "#B96F50"
OLIVE = "#899078"
SAND = "#C7BDA9"
GREY = "#77746D"

CHART_COLORS = [
    TERRACOTTA,
    OLIVE,
    SAND,
    "#A7A294",
    "#8D7567",
    "#C5A88B"
]


# =====================================================
# 4. LOAD DATASET
# =====================================================

@st.cache_data
def load_data():

    current_folder = os.path.dirname(os.path.abspath(__file__))

    dataset_path = os.path.join(
        current_folder,
        "..",
        "Dataset",
        "Processed_Restaurant_Data.csv"
    )

    data = pd.read_csv(dataset_path)

    return data


df = load_data()

rated_df = df[df["Aggregate rating"] > 0].copy()


# =====================================================
# 5. PREPARE CUISINE DATA
# =====================================================

@st.cache_data
def prepare_cuisines(data):

    cuisine_data = data.dropna(subset=["Cuisines"]).copy()

    cuisine_data["Cuisines"] = (
        cuisine_data["Cuisines"].str.split(",")
    )

    cuisine_data = cuisine_data.explode("Cuisines")

    cuisine_data["Cuisines"] = (
        cuisine_data["Cuisines"].str.strip()
    )

    return cuisine_data


cuisine_df = prepare_cuisines(df)


# =====================================================
# 6. PREPARE SERVICE LABELS
# =====================================================

def service_label(value):

    if value == 1:
        return "Yes"

    return "No"


df["Booking Status"] = (
    df["Has Table Booking"].apply(service_label)
)

df["Delivery Status"] = (
    df["Has Online Delivery"].apply(service_label)
)


# =====================================================
# 7. COMMON CHART SETTINGS
# =====================================================

def style_chart(fig, height=380):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor=CHARCOAL,
        plot_bgcolor=CHARCOAL,
        font=dict(
            family="Arial",
            color=IVORY,
            size=12
        ),
        title_font=dict(
            size=16,
            color=IVORY
        ),
        margin=dict(
            l=30,
            r=25,
            t=55,
            b=35
        ),
        legend=dict(
            font=dict(color=IVORY)
        ),
        hoverlabel=dict(
            bgcolor=CARD,
            font_color=IVORY
        )
    )

    fig.update_xaxes(
        gridcolor="#393733",
        zerolinecolor="#393733"
    )

    fig.update_yaxes(
        gridcolor="#393733",
        zerolinecolor="#393733"
    )

    return fig


def page_heading(title, description, eyebrow="RESTAURANT INTELLIGENCE"):

    st.caption(eyebrow)

    st.title(title)

    st.write(description)

    st.divider()


# =====================================================
# 8. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.markdown(
    """
    <div style="padding-top:10px;">
        <h2 style="font-size:23px;">🍽️ Restaurant Intelligence</h2>
        <p style="color:#C7BDA9;font-size:13px;">
            Data, dining and discovery.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

page = st.sidebar.radio(
    "EXPLORE",
    [
        "Overview",
        "Restaurant Analysis",
        "Customer Preferences",
        "Service Analysis",
        "Rating Prediction"
    ],
    label_visibility="visible"
)

st.sidebar.divider()

st.sidebar.markdown(
    """
    <div style="padding-top:10px;">
        <p style="font-size:12px;color:#AAA397;">
            DATA SCIENCE PROJECT
        </p>
        <p style="font-size:13px;color:#C7BDA9;">
            Cognifyz Internship
        </p>
        <p style="font-size:11px;color:#77746D;">
            Restaurant Dataset · Analytics · ML
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# PAGE 1: OVERVIEW
# =====================================================

if page == "Overview":

    page_heading(
        "Restaurant Analytics",
        "An overview of restaurant distribution, customer ratings, "
        "pricing and dining trends."
    )

    # KPI SECTION

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Restaurants",
        f"{len(df):,}"
    )

    col2.metric(
        "Average Rating",
        f"{rated_df['Aggregate rating'].mean():.2f} / 5"
    )

    col3.metric(
        "Total Customer Votes",
        f"{df['Votes'].sum():,}"
    )

    col4.metric(
        "Cities Covered",
        f"{df['City'].nunique():,}"
    )

    st.divider()

    # CHART SECTION

    st.subheader("Restaurant Landscape")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Rating Distribution**")

        fig = px.histogram(
            rated_df,
            x="Aggregate rating",
            nbins=20,
            color_discrete_sequence=[TERRACOTTA],
            labels={
                "Aggregate rating": "Restaurant Rating",
                "count": "Number of Restaurants"
            }
        )

        fig.update_layout(showlegend=False)

        fig = style_chart(fig)

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.markdown("**Distribution by Price Range**")

        price_counts = (
            df["Price range"]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        price_counts.columns = [
            "Price Range",
            "Restaurant Count"
        ]

        fig = px.pie(
            price_counts,
            values="Restaurant Count",
            names="Price Range",
            hole=0.55,
            color_discrete_sequence=CHART_COLORS
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        fig = style_chart(fig)

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # CITY ANALYSIS

    st.subheader("Geographical Distribution")

    city_counts = (
        df["City"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    city_counts.columns = [
        "City",
        "Restaurant Count"
    ]

    fig = px.bar(
        city_counts,
        x="Restaurant Count",
        y="City",
        orientation="h",
        color_discrete_sequence=[OLIVE],
        text_auto=True
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"},
        showlegend=False
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "Overview of the restaurant dataset, including rated and unrated restaurants."
    )


# =====================================================
# PAGE 2: RESTAURANT ANALYSIS
# =====================================================

elif page == "Restaurant Analysis":

    page_heading(
        "Restaurant Analysis",
        "Explore restaurant distribution, pricing and ratings "
        "across different cities."
    )

    # FILTERS

    col1, col2 = st.columns(2)

    with col1:

        selected_city = st.selectbox(
            "Select City",
            ["All Cities"] + sorted(
                df["City"].dropna().unique().tolist()
            )
        )

    with col2:

        selected_price = st.multiselect(
            "Price Range",
            [1, 2, 3, 4],
            default=[1, 2, 3, 4]
        )

    filtered_df = df.copy()

    if selected_city != "All Cities":

        filtered_df = filtered_df[
            filtered_df["City"] == selected_city
        ]

    filtered_df = filtered_df[
        filtered_df["Price range"].isin(selected_price)
    ]

    st.divider()

    # KPI CARDS

    filtered_rated = filtered_df[
        filtered_df["Aggregate rating"] > 0
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Restaurants",
        f"{len(filtered_df):,}"
    )

    col2.metric(
        "Average Rating",
        f"{filtered_rated['Aggregate rating'].mean():.2f}"
        if len(filtered_rated) > 0 else "N/A"
    )

    col3.metric(
        "Average Cost for Two",
        f"{filtered_df['Average Cost for two'].mean():,.0f}"
        if len(filtered_df) > 0 else "N/A"
    )

    st.divider()

    # CHARTS

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Average Rating by Price Range")

        price_rating = (
            filtered_rated
            .groupby("Price range")["Aggregate rating"]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            price_rating,
            x="Price range",
            y="Aggregate rating",
            color_discrete_sequence=[TERRACOTTA],
            text_auto=".2f"
        )

        fig = style_chart(fig)

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        st.subheader("Restaurant Count by City")

        city_data = (
            filtered_df["City"]
            .value_counts()
            .head(10)
            .reset_index()
        )

        city_data.columns = [
            "City",
            "Restaurant Count"
        ]

        fig = px.bar(
            city_data,
            x="Restaurant Count",
            y="City",
            orientation="h",
            color_discrete_sequence=[OLIVE]
        )

        fig.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        fig = style_chart(fig)

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # DATA TABLE

    st.subheader("Restaurant Records")

    display_columns = [
        "Restaurant Name",
        "City",
        "Cuisines",
        "Price range",
        "Aggregate rating",
        "Votes"
    ]

    st.dataframe(
        filtered_df[display_columns],
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD BUTTON

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "↓ Download Filtered Restaurant Data",
        data=csv_data,
        file_name="filtered_restaurant_data.csv",
        mime="text/csv"
    )


# =====================================================
# PAGE 3: CUSTOMER PREFERENCES
# =====================================================

elif page == "Customer Preferences":

    page_heading(
        "Customer Preferences",
        "Understand customer preferences through cuisine popularity, "
        "restaurant ratings and customer engagement."
    )

    st.subheader("Cuisine Popularity")

    popular_cuisines = (
        cuisine_df
        .groupby("Cuisines")["Votes"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    popular_cuisines.columns = [
        "Cuisine",
        "Customer Votes"
    ]

    fig = px.bar(
        popular_cuisines,
        x="Customer Votes",
        y="Cuisine",
        orientation="h",
        color_discrete_sequence=[TERRACOTTA],
        text_auto=",.0f"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    fig = style_chart(fig, height=430)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Highest Rated Cuisines")

    rated_cuisine_df = cuisine_df[
        cuisine_df["Aggregate rating"] > 0
    ]

    cuisine_ratings = (
        rated_cuisine_df
        .groupby("Cuisines")
        .agg(
            Average_Rating=("Aggregate rating", "mean"),
            Restaurant_Count=("Restaurant ID", "count")
        )
        .reset_index()
    )

    cuisine_ratings = cuisine_ratings[
        cuisine_ratings["Restaurant_Count"] >= 20
    ]

    top_rated_cuisines = (
        cuisine_ratings
        .sort_values(
            "Average_Rating",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        top_rated_cuisines,
        x="Average_Rating",
        y="Cuisines",
        orientation="h",
        color_discrete_sequence=[OLIVE],
        text_auto=".2f"
    )

    fig.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    fig = style_chart(fig, height=430)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Cuisine Analysis Table")

    cuisine_table = cuisine_ratings.sort_values(
        "Average_Rating",
        ascending=False
    )

    cuisine_table = cuisine_table.rename(
        columns={
            "Cuisines": "Cuisine",
            "Average_Rating": "Average Rating",
            "Restaurant_Count": "Restaurant Count"
        }
    )

    st.dataframe(
        cuisine_table,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# PAGE 4: SERVICE ANALYSIS
# =====================================================

elif page == "Service Analysis":

    page_heading(
        "Service Analysis",
        "Analyze the relationship between restaurant services, "
        "customer ratings and price ranges."
    )

    # SERVICE AVAILABILITY

    st.subheader("Service Availability")

    col1, col2 = st.columns(2)

    with col1:

        booking_counts = (
            df["Booking Status"]
            .value_counts()
            .reindex(["Yes", "No"], fill_value=0)
            .reset_index()
        )

        booking_counts.columns = [
            "Availability",
            "Restaurant Count"
        ]

        fig = px.pie(
            booking_counts,
            values="Restaurant Count",
            names="Availability",
            hole=0.55,
            color="Availability",
            color_discrete_map={
                "Yes": OLIVE,
                "No": TERRACOTTA
            }
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig = style_chart(fig)

        st.markdown("**Table Booking**")

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        delivery_counts = (
            df["Delivery Status"]
            .value_counts()
            .reindex(["Yes", "No"], fill_value=0)
            .reset_index()
        )

        delivery_counts.columns = [
            "Availability",
            "Restaurant Count"
        ]

        fig = px.pie(
            delivery_counts,
            values="Restaurant Count",
            names="Availability",
            hole=0.55,
            color="Availability",
            color_discrete_map={
                "Yes": OLIVE,
                "No": TERRACOTTA
            }
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig = style_chart(fig)

        st.markdown("**Online Delivery**")

        st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # BOOKING AND RATINGS

    st.subheader("Table Booking and Customer Ratings")

    booking_rating = (
    rated_df
    .assign(
        Booking_Status=lambda x: x["Has Table Booking"].map({
            1: "Yes",
            0: "No"
        })
    )
    .groupby("Booking_Status")["Aggregate rating"]
    .mean()
    .reindex(["Yes", "No"])
    .reset_index()
)
    booking_rating.columns = [
        "Table Booking",
        "Average Rating"
    ]

    fig = px.bar(
        booking_rating,
        x="Table Booking",
        y="Average Rating",
        color="Table Booking",
        color_discrete_map={
            "Yes": OLIVE,
            "No": TERRACOTTA
        },
        text_auto=".2f"
    )

    fig.update_layout(showlegend=False)

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ONLINE DELIVERY BY PRICE RANGE

    st.subheader("Online Delivery by Price Range")

    delivery_price = (
        df.groupby("Price range")["Has Online Delivery"]
        .mean()
        .mul(100)
        .reset_index()
    )

    delivery_price.columns = [
        "Price Range",
        "Online Delivery Percentage"
    ]

    fig = px.bar(
        delivery_price,
        x="Price Range",
        y="Online Delivery Percentage",
        color_discrete_sequence=[TERRACOTTA],
        text_auto=".1f"
    )

    fig.update_traces(
        texttemplate="%{y:.1f}%"
    )

    fig.update_layout(
        yaxis_title="Restaurants Offering Delivery (%)",
        xaxis_title="Price Range",
        showlegend=False
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)


# =====================================================
# PAGE 5: RATING PREDICTION
# =====================================================

elif page == "Rating Prediction":

    page_heading(
        "Restaurant Rating Prediction",
        "Estimate restaurant ratings using a trained Random Forest "
        "regression model.",
        "MACHINE LEARNING"
    )

    # LOAD MODEL

    @st.cache_resource
    def load_model():

        current_folder = os.path.dirname(
            os.path.abspath(__file__)
        )

        model_path = os.path.join(
            current_folder,
            "restaurant_model_bundle.pkl"
        )

        return joblib.load(model_path)

    try:

        model_bundle = load_model()

        model = model_bundle["model"]

        model_columns = model_bundle["columns"]

    except Exception as error:

        st.error(
            f"Unable to load the prediction model: {error}"
        )

        st.stop()

    st.subheader("Restaurant Information")

    st.write(
        "Enter the restaurant details below to generate an estimated rating."
    )

    col1, col2 = st.columns(2)

    with col1:

        restaurant_name = st.text_input(
            "Restaurant Name",
            placeholder="Enter restaurant name"
        )

        city = st.selectbox(
            "City",
            sorted(df["City"].dropna().unique())
        )

        price_range = st.selectbox(
            "Price Range",
            [1, 2, 3, 4]
        )

        average_cost = st.number_input(
            "Average Cost for Two",
            min_value=0,
            value=800,
            step=100
        )

    with col2:

        cuisine = st.selectbox(
            "Cuisine",
            sorted(
                cuisine_df["Cuisines"]
                .dropna()
                .unique()
            )
        )

        address = st.text_input(
            "Restaurant Address",
            placeholder="Enter restaurant address"
        )

        table_booking = st.selectbox(
            "Table Booking",
            ["Yes", "No"]
        )

        online_delivery = st.selectbox(
            "Online Delivery",
            ["Yes", "No"]
        )

    votes = st.number_input(
        "Number of Customer Votes",
        min_value=0,
        value=100,
        step=10
    )

    st.divider()

    # PREDICTION BUTTON

    if st.button(
        "Predict Restaurant Rating",
        type="primary",
        use_container_width=True
    ):

        if (
            not restaurant_name.strip()
            or not address.strip()
        ):

            st.warning(
                "Please enter the restaurant name and address."
            )

        else:

            input_data = pd.DataFrame([{

                "Price range": price_range,

                "Average Cost for two": average_cost,

                "Votes": votes,

                "Has Table Booking": (
                    1 if table_booking == "Yes" else 0
                ),

                "Has Online Delivery": (
                    1 if online_delivery == "Yes" else 0
                ),

                "Restaurant Name Length": len(
                    restaurant_name
                ),

                "Address Length": len(address),

                "City": city,

                "Cuisines": cuisine

            }])

            # ENCODE CATEGORICAL FEATURES

            input_encoded = pd.get_dummies(
                input_data,
                columns=["City", "Cuisines"],
                dtype=int
            )

            # MATCH TRAINING FEATURES

            input_encoded = input_encoded.reindex(
                columns=model_columns,
                fill_value=0
            )

            # GENERATE PREDICTION

            prediction = model.predict(
                input_encoded
            )[0]

            prediction = max(
                0,
                min(5, prediction)
            )

            st.success(
                "Prediction generated successfully!"
            )

            st.divider()

            st.subheader("Prediction Result")

            result_col1, result_col2 = st.columns(2)

            with result_col1:

                st.metric(
                    "Estimated Aggregate Rating",
                    f"{prediction:.2f} / 5"
                )

            with result_col2:

                if prediction >= 4:

                    rating_status = "High"

                elif prediction >= 3:

                    rating_status = "Moderate"

                else:

                    rating_status = "Low"

                st.metric(
                    "Rating Category",
                    rating_status
                )

            st.progress(
                float(prediction / 5)
            )

            st.caption(
                "The prediction is an estimate based on the supplied "
                "features and the trained model. It is not a guaranteed "
                "customer rating. Customer votes are included as an "
                "input feature."
            )


# =====================================================
# 9. FOOTER
# =====================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;padding:12px 0;">
        <p style="color:#C7BDA9;font-size:12px;">
            RESTAURANT INTELLIGENCE · DATA ANALYTICS
        </p>
        <p style="color:#77746D;font-size:11px;">
            Cognifyz Data Science Internship Project
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
