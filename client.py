import streamlit as st 
import numpy as np
import main as m
import app as a 
import time
import plotly.express as px

# ----------------- Custom CSS -----------------
st.markdown("""
<style>
/* Main app styling */
.stApp {
    background: linear-gradient(135deg, #f5f7fa 0%, #e4e8f0 100%);
    background-attachment: fixed;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

/* Sidebar styling */
.css-1d391kg {
    background-color: #2c3e50;
    color: white;
    padding: 2rem 1rem;
}

/* Title and headers */
.stApp h1 {
    color: #2c3e50;
    font-weight: 700;
    margin: 0.5rem 0 1rem 0;
}

.stApp h2 {
    color: #34495e;
    font-weight: 600;
    margin: 0.8rem 0 0.5rem 0;
    padding-bottom: 0.3rem;
    border-bottom: 2px solid #3498db;
}

/* Main container */
.main .block-container {
    max-width: 95%;
    padding: 2rem 2.5rem;
}

/* Cards and containers */
.stDataFrame, .stAlert, .stMarkdown, .stTable {
    border-radius: 8px;
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    padding: 1rem;
    margin: 0.5rem 0 1rem 0;
    background-color: white;
    width: 105%;
    max-width: 105%;
    overflow-x: auto;
}

/* Table styling */
table.dataframe {
    width: 105%;
    border-collapse: collapse;
    margin: 1rem 0;
    font-size: 0.9em;
    min-width: 105%;
    box-shadow: 0 0 20px rgba(0, 0, 0, 0.05);
    border-radius: 8px;
    overflow: hidden;
    table-layout: auto;
}

table.dataframe thead tr {
    background-color: #2c3e50;
    color: #ffffff;
    text-align: left;
    font-weight: bold;
}

table.dataframe th,
table.dataframe td {
    padding: 12px 15px;
    text-align: left;
    border-bottom: 1px solid #dddddd;
}

table.dataframe tbody tr:nth-of-type(even) {
    background-color: #f9f9f9;
}

table.dataframe tbody tr:last-of-type {
    border-bottom: 2px solid #2c3e50;
}

table.dataframe tbody tr:hover {
    background-color: #f1f1f1;
    cursor: pointer;
}

/* Ensure proper text wrapping */
table.dataframe td {
    word-wrap: break-word;
    max-width: 300px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}

/* Scrollable container for tables */
.stDataFrame > div[data-testid='stDataFrameContainer'] {
    overflow-x: auto;
    border-radius: 8px;
}

/* Make sure all tables are full width */
.stDataFrame > div[data-testid='stDataFrameContainer'] > div {
    width: 100% !important;
}

/* Improve select boxes and inputs */
.stSelectbox > div > div, .stTextInput > div > div {
    border-radius: 8px !important;
    border: 1px solid #e0e0e0 !important;
    transition: all 0.3s ease !important;
}

.stSelectbox > div > div:hover, .stTextInput > div > div:hover {
    border-color: #3498db !important;
    box-shadow: 0 0 0 2px rgba(52, 152, 219, 0.2) !important;
}

/* Improve metric cards */
.stMetric {
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    padding: 1rem;
    margin-bottom: 1rem;
    background-color: white;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.stMetric:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
}

/* Buttons and interactive elements */
.stButton>button {
    background-color: #3498db;
    color: white;
    border-radius: 5px;
    padding: 0.5rem 1rem;
    border: none;
    transition: all 0.3s ease;
}

.stButton>button:hover {
    background-color: #2980b9;
    transform: translateY(-1px);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

/* Select boxes and inputs */
.stSelectbox, .stTextInput, .stNumberInput {
    margin-bottom: 1rem;
}

/* Loading spinner */
.stSpinner > div {
    border-color: #3498db transparent transparent transparent !important;
}

/* Custom scrollbar */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #f1f1f1;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: #3498db;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #2980b9;
}
</style>
""", unsafe_allow_html=True)

# ----------------- Helpers -----------------
def filter_data(df, year, country):
    if year != 'Overall':
        df = df[df['Year'] == int(year)]
    if country != 'Overall':
        df = df[df['region'] == country]
    return df

def medal_summary_table(df, group_cols):
    """Return medal summary grouped by given columns."""
    summary = df[df['Medal'].notna()].groupby(group_cols + ['Medal']).size().unstack(fill_value=0)
    for medal in ['Gold', 'Silver', 'Bronze']:
        if medal not in summary.columns:
            summary[medal] = 0
    summary['Total'] = summary.sum(axis=1)
    return summary[['Gold', 'Silver', 'Bronze', 'Total']].sort_values('Total', ascending=False)

# ----------------- Data Loading -----------------
if 'loading' not in st.session_state:
    st.session_state.loading = False

@st.cache_data(show_spinner=False)
def load_data():
    return m.load_preprocess()

with st.spinner('Loading data... This may take a moment.'):
    df = load_data()

# ----------------- Sidebar -----------------
st.sidebar.title('🏅 Olympic Analyzer')
# st.sidebar.markdown("---")

menu_options = {
    'Medal Tally': '🏆',
    'Overall Analysis': '📊',
    'Country Analysis': '🌍',
    'Athlete Analysis': '🏃'
}

user_menu = st.sidebar.radio(
    'Select an option:',
    list(menu_options.keys()),
    format_func=lambda x: f"{menu_options[x]} {x}"
)

# ----------------- Main Content -----------------
st.title('Olympic Games Analysis')
st.markdown(f"## {menu_options[user_menu]} {user_menu}")
st.markdown("<div style='margin: 0.5rem 0 1rem;'></div>", unsafe_allow_html=True)

if user_menu == 'Medal Tally':
    years = ['Overall'] + sorted(df['Year'].unique().tolist())
    countries = ['Overall'] + sorted(df['region'].dropna().unique().tolist())

    col1, col2 = st.columns(2)
    with col1:
        selected_year = st.selectbox('Select Year', years, key='year_select')
    with col2:
        selected_country = st.selectbox('Select Country', countries, key='country_select')

    temp_df = filter_data(df, selected_year, selected_country)

    if not temp_df.empty:
        gold = temp_df[temp_df['Medal'] == 'Gold'].shape[0]
        silver = temp_df[temp_df['Medal'] == 'Silver'].shape[0]
        bronze = temp_df[temp_df['Medal'] == 'Bronze'].shape[0]
        total = gold + silver + bronze

        st.markdown("### Medal Counts")
        col1, col2, col3, col4 = st.columns(4)
        with col1: st.metric("🥇 Gold", gold)
        with col2: st.metric("🥈 Silver", silver)
        with col3: st.metric("🥉 Bronze", bronze)
        with col4: st.metric("🏆 Total", total)

        st.markdown("### Detailed Breakdown")
        if selected_country == 'Overall':
            medal_summary = medal_summary_table(temp_df, ['region'])
        else:
            medal_summary = medal_summary_table(temp_df, ['Year'])

        if not medal_summary.empty:
            st.dataframe(medal_summary, use_container_width=True, column_config={
                'Gold': st.column_config.NumberColumn("🥇 Gold"),
                'Silver': st.column_config.NumberColumn("🥈 Silver"),
                'Bronze': st.column_config.NumberColumn("🥉 Bronze"),
                'Total': st.column_config.NumberColumn("🏆 Total")
            })
        else:
            st.info("No medal data available for the selected filters.")
    else:
        st.warning("No data available for the selected filters.")

elif user_menu == 'Overall Analysis':
    st.markdown("### 🏅 Key Statistics")
    col1, col2, col3 = st.columns(3)
    with col1: st.metric("Total Editions", df['Year'].nunique())
    with col2: st.metric("Total Sports", df['Sport'].nunique())
    with col3: st.metric("Total Athletes", df['Name'].nunique())

    st.markdown("### 📈 Participation Over Time")
    nations_over_time = df.groupby('Year')['NOC'].nunique().reset_index()
    st.line_chart(nations_over_time, x='Year', y='NOC', use_container_width=True, color='#3498db')

    events_over_time = df.groupby('Year')['Event'].nunique().reset_index()
    st.bar_chart(events_over_time, x='Year', y='Event', use_container_width=True, color='#2ecc71')

    st.markdown("### 🏆 Top Sports")
    top_sports = df['Sport'].value_counts().head(10).reset_index()
    top_sports.columns = ['Sport', 'Count']
    st.bar_chart(top_sports, x='Sport', y='Count', use_container_width=True, color='#9b59b6')

elif user_menu == 'Country Analysis':
    country_list = ['Overall'] + sorted(df['region'].dropna().unique().tolist())
    selected_country = st.selectbox('Select a Country', country_list)

    if selected_country != 'Overall':
        country_medals = df[df['region'] == selected_country].groupby('Year')['Medal'].count().reset_index()
        st.markdown(f"### 🏅 {selected_country}'s Medal Tally Over Years")
        st.line_chart(country_medals, x='Year', y='Medal', use_container_width=True, color='#3498db')

        st.markdown(f"### 🏆 Top Sports for {selected_country}")
        top_sports = df[df['region'] == selected_country]['Sport'].value_counts().head(10).reset_index()
        top_sports.columns = ['Sport', 'Medals']
        st.bar_chart(top_sports, x='Sport', y='Medals', use_container_width=True, color='#2ecc71')

        st.markdown(f"### 👑 Top Athletes from {selected_country}")
        top_athletes = df[df['region'] == selected_country].groupby('Name')['Medal'].count().nlargest(10).reset_index()
        st.dataframe(top_athletes, use_container_width=True, hide_index=True)
    else:
        st.info("Please select a specific country to view detailed analysis.")

elif user_menu == 'Athlete Analysis':
    st.markdown("### 📊 Age Distribution by Medal Type")
    medal_ages = df[df['Medal'].notna()][['Age', 'Medal']].dropna()
    fig = px.histogram(
        medal_ages, x='Age', color='Medal',
        color_discrete_map={'Gold': '#FFD700', 'Silver': '#C0C0C0', 'Bronze': '#CD7F32'},
        barmode='overlay',
        title='Age Distribution by Medal Type',
        labels={'Age': 'Age', 'count': 'Number of Athletes'}
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### 📏 Height vs Weight by Sport")
    sport_list = ['Overall'] + sorted(df['Sport'].dropna().unique().tolist())
    selected_sport = st.selectbox('Select Sport', sport_list)

    sport_data = df.dropna(subset=['Height', 'Weight'])
    if selected_sport != 'Overall':
        sport_data = sport_data[sport_data['Sport'] == selected_sport]

    if not sport_data.empty:
        fig = px.scatter(
            sport_data.head(500),
            x='Weight', y='Height', color='Medal',
            hover_data=['Name', 'Year'],
            title=f'Height vs Weight for {selected_sport if selected_sport != "Overall" else "All Sports"}',
            color_discrete_map={'Gold': '#FFD700', 'Silver': '#C0C0C0', 'Bronze': '#CD7F32'}
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data available for the selected filters.")

# ----------------- Footer -----------------
st.markdown("""
    <div style="margin-top: 4rem; padding: 2rem 1rem; text-align: center; color: #7f8c8d; background-color: #f8f9fa; border-radius: 8px;">
        <p style="margin: 0;">© 2025 Olympic Data Analyzer | Built with Streamlit</p>
        <p style="margin: 0.5rem 0 0; font-size: 0.9em; color: #95a5a6;">Data Source: 120 years of Olympic history dataset</p>
    </div>
""", unsafe_allow_html=True)
