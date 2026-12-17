import pandas as pd
import streamlit as st

st.set_page_config(page_title="Major Software Dashboard", page_icon="💻", layout="wide")

st.title("💻 Major Software Dashboard")
st.caption("A single-page overview of widely used software products.")

# Sample dataset of major software products (at least 5 rows and 4 columns)
software_data = pd.DataFrame(
    [
        {
            "Name": "Microsoft Windows",
            "Category": "Operating System",
            "Developer": "Microsoft",
            "Main Language": "C/C++",
            "Initial Release": 1985,
            "Latest Stable Version": "11",
            "License": "Proprietary",
            "Primary Platform": "Desktop",
            "Estimated Users (M)": 1400,
        },
        {
            "Name": "macOS",
            "Category": "Operating System",
            "Developer": "Apple",
            "Main Language": "C/C++",
            "Initial Release": 2001,
            "Latest Stable Version": "15 (Sequoia)",
            "License": "Proprietary",
            "Primary Platform": "Desktop",
            "Estimated Users (M)": 100,
        },
        {
            "Name": "Linux (Kernel)",
            "Category": "Operating System",
            "Developer": "Community / Linux Foundation",
            "Main Language": "C",
            "Initial Release": 1991,
            "Latest Stable Version": "6.x",
            "License": "GPL-2.0",
            "Primary Platform": "Server/Desktop/Embedded",
            "Estimated Users (M)": 40,
        },
        {
            "Name": "Google Chrome",
            "Category": "Web Browser",
            "Developer": "Google",
            "Main Language": "C++",
            "Initial Release": 2008,
            "Latest Stable Version": "131",
            "License": "Proprietary",
            "Primary Platform": "Cross-platform",
            "Estimated Users (M)": 3300,
        },
        {
            "Name": "Mozilla Firefox",
            "Category": "Web Browser",
            "Developer": "Mozilla Foundation",
            "Main Language": "C++",
            "Initial Release": 2004,
            "Latest Stable Version": "133",
            "License": "MPL-2.0",
            "Primary Platform": "Cross-platform",
            "Estimated Users (M)": 200,
        },
        {
            "Name": "Microsoft Office",
            "Category": "Productivity Suite",
            "Developer": "Microsoft",
            "Main Language": "C++",
            "Initial Release": 1990,
            "Latest Stable Version": "2024 / Microsoft 365",
            "License": "Proprietary",
            "Primary Platform": "Cross-platform",
            "Estimated Users (M)": 1200,
        },
        {
            "Name": "Adobe Photoshop",
            "Category": "Graphics Editor",
            "Developer": "Adobe",
            "Main Language": "C++",
            "Initial Release": 1990,
            "Latest Stable Version": "2025 (26.x)",
            "License": "Proprietary",
            "Primary Platform": "Desktop",
            "Estimated Users (M)": 30,
        },
        {
            "Name": "Visual Studio Code",
            "Category": "Code Editor",
            "Developer": "Microsoft",
            "Main Language": "TypeScript",
            "Initial Release": 2015,
            "Latest Stable Version": "1.95",
            "License": "MIT (source) / Proprietary (binary)",
            "Primary Platform": "Cross-platform",
            "Estimated Users (M)": 50,
        },
        {
            "Name": "Slack",
            "Category": "Collaboration",
            "Developer": "Salesforce",
            "Main Language": "JavaScript",
            "Initial Release": 2013,
            "Latest Stable Version": "Rolling",
            "License": "Proprietary",
            "Primary Platform": "Cross-platform",
            "Estimated Users (M)": 65,
        },
        {
            "Name": "Zoom",
            "Category": "Video Conferencing",
            "Developer": "Zoom Video Communications",
            "Main Language": "C++",
            "Initial Release": 2013,
            "Latest Stable Version": "6.x",
            "License": "Proprietary",
            "Primary Platform": "Cross-platform",
            "Estimated Users (M)": 300,
        },
    ]
)

# Sidebar filters
st.sidebar.header("Filters")

# Interactive filter: selectbox for the categorical "Main Language" column
languages = ["All"] + sorted(software_data["Main Language"].unique().tolist())
selected_language = st.sidebar.selectbox("Main Language", languages)

categories = ["All"] + sorted(software_data["Category"].unique().tolist())
selected_category = st.sidebar.selectbox("Category", categories)

platforms = ["All"] + sorted(software_data["Primary Platform"].unique().tolist())
selected_platform = st.sidebar.selectbox("Primary Platform", platforms)

search = st.sidebar.text_input("Search by name or developer")

# Apply filters to the dataframe
filtered = software_data.copy()
if selected_language != "All":
    filtered = filtered[filtered["Main Language"] == selected_language]
if selected_category != "All":
    filtered = filtered[filtered["Category"] == selected_category]
if selected_platform != "All":
    filtered = filtered[filtered["Primary Platform"] == selected_platform]
if search:
    query = search.lower()
    filtered = filtered[
        filtered["Name"].str.lower().str.contains(query)
        | filtered["Developer"].str.lower().str.contains(query)
    ]

# Key metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("Software Products", len(filtered))
col2.metric("Categories", filtered["Category"].nunique())
col3.metric("Total Estimated Users (M)", f"{int(filtered['Estimated Users (M)'].sum()):,}")
oldest = int(filtered["Initial Release"].min()) if not filtered.empty else "N/A"
col4.metric("Oldest Release Year", oldest)

st.divider()

# Charts and table
left, right = st.columns([2, 1])

with left:
    st.subheader("Software Catalog")
    st.dataframe(
        filtered.reset_index(drop=True),
        use_container_width=True,
        hide_index=True,
    )

with right:
    st.subheader("Users by Software (M)")
    if not filtered.empty:
        chart_data = filtered.set_index("Name")["Estimated Users (M)"].sort_values(ascending=False)
        st.bar_chart(chart_data)
    else:
        st.info("No software matches the selected filters.")

st.subheader("Category Breakdown")
if not filtered.empty:
    category_counts = (
        filtered["Category"].value_counts().rename_axis("Category").reset_index(name="Count")
    )
    st.bar_chart(category_counts.set_index("Category"))
else:
    st.info("No data to display.")

st.caption("Note: User counts are approximate estimates for demonstration purposes.")
