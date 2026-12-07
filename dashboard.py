
import streamlit as st
import pandas as pd
import plotly.express as px
import os

from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


# ==========================================
# 1. STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Retro Games Analytics",
    page_icon="🎮",
    layout="wide"
)

st.title("🎮 Amazon Retro Games Analytics")

st.caption(
    "Product Research and Price Analysis Dashboard"
)


# ==========================================
# 2. PDF REPORT GENERATION FUNCTION
# ==========================================

def generate_pdf_report(data):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    elements = []

    styles = getSampleStyleSheet()

    # Report title
    elements.append(
        Paragraph(
            "Amazon Retro Games Analytics Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 10))

    elements.append(
        Paragraph(
            f"Report Generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 15))

    # ======================================
    # PRODUCT KPI ANALYSIS
    # ======================================

    total_products = len(data)

    average_price = data["price"].mean()

    average_rating = data["rating"].mean()

    highest_price = data["price"].max()

    lowest_price = data["price"].min()

    median_price = data["price"].median()

    total_reviews = (
        data["reviews"].sum()
        if "reviews" in data.columns
        else 0
    )

    elements.append(
        Paragraph(
            "1. Executive Summary",
            styles["Heading2"]
        )
    )

    summary_data = [
        ["Metric", "Value"],
        ["Total Products", str(total_products)],
        ["Average Price", f"INR {average_price:,.2f}"],
        ["Median Price", f"INR {median_price:,.2f}"],
        ["Average Rating", f"{average_rating:.2f}/5"],
        ["Highest Price", f"INR {highest_price:,.2f}"],
        ["Lowest Price", f"INR {lowest_price:,.2f}"],
        ["Total Review Count", f"{total_reviews:,.0f}"]
    ]

    summary_table = Table(
        summary_data,
        colWidths=[65 * mm, 65 * mm]
    )

    summary_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 7),
            ("FONTSIZE", (0, 0), (-1, -1), 9)
        ])
    )

    elements.append(summary_table)

    elements.append(Spacer(1, 20))

    # ======================================
    # PRODUCT DETAILS
    # ======================================

    elements.append(
        Paragraph(
            "2. Product Details",
            styles["Heading2"]
        )
    )

    product_data = [[
        "Product Name",
        "Price (INR)",
        "Rating",
        "Reviews",
        "Category"
    ]]

    for _, row in data.iterrows():

        product_data.append([
            str(row.get("product_name", "N/A"))[:55],
            f"{row['price']:,.2f}",
            f"{row['rating']:.1f}",
            str(row.get("reviews", "N/A")),
            str(row.get("category", "N/A"))
        ])

    product_table = Table(
        product_data,
        colWidths=[
            100 * mm,
            35 * mm,
            25 * mm,
            30 * mm,
            55 * mm
        ],
        repeatRows=1
    )

    product_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 6),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
        ])
    )

    elements.append(product_table)

    elements.append(PageBreak())

    # ======================================
    # PRICE ANALYSIS
    # ======================================

    elements.append(
        Paragraph(
            "3. Price Analysis",
            styles["Heading2"]
        )
    )

    price_difference = highest_price - lowest_price

    cheapest_product = data.loc[
        data["price"].idxmin()
    ]

    expensive_product = data.loc[
        data["price"].idxmax()
    ]

    price_analysis = f"""
    Average Price: INR {average_price:,.2f}<br/>
    Median Price: INR {median_price:,.2f}<br/>
    Highest Price: INR {highest_price:,.2f}<br/>
    Lowest Price: INR {lowest_price:,.2f}<br/>
    Price Difference: INR {price_difference:,.2f}<br/><br/>

    Cheapest Product: {cheapest_product['product_name']}<br/>
    Most Expensive Product: {expensive_product['product_name']}
    """

    elements.append(
        Paragraph(
            price_analysis,
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    # ======================================
    # RATING ANALYSIS
    # ======================================

    elements.append(
        Paragraph(
            "4. Rating Analysis",
            styles["Heading2"]
        )
    )

    highest_rated = data.loc[
        data["rating"].idxmax()
    ]

    lowest_rated = data.loc[
        data["rating"].idxmin()
    ]

    rating_analysis = f"""
    Average Rating: {average_rating:.2f}/5<br/>
    Highest Rated Product: {highest_rated['product_name']}<br/>
    Highest Rating: {highest_rated['rating']}/5<br/>
    Lowest Rated Product: {lowest_rated['product_name']}<br/>
    Lowest Rating: {lowest_rated['rating']}/5
    """

    elements.append(
        Paragraph(
            rating_analysis,
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    # ======================================
    # CATEGORY ANALYSIS
    # ======================================

    elements.append(
        Paragraph(
            "5. Category Analysis",
            styles["Heading2"]
        )
    )

    category_counts = (
        data["category"]
        .fillna("Unknown")
        .value_counts()
    )

    category_data = [
        ["Category", "Number of Products"]
    ]

    for category, count in category_counts.items():

        category_data.append([
            str(category),
            str(count)
        ])

    category_table = Table(
        category_data,
        colWidths=[90 * mm, 70 * mm]
    )

    category_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 7)
        ])
    )

    elements.append(category_table)

    elements.append(Spacer(1, 20))

    # ======================================
    # BUSINESS INSIGHTS
    # ======================================

    elements.append(
        Paragraph(
            "6. Key Findings",
            styles["Heading2"]
        )
    )

    insights = [
        f"Total products analyzed: {total_products}",
        f"Average product price: INR {average_price:,.2f}",
        f"Average product rating: {average_rating:.2f}/5",
        f"Price range: INR {lowest_price:,.2f} to INR {highest_price:,.2f}",
        f"Number of product categories: {data['category'].nunique()}"
    ]

    for insight in insights:

        elements.append(
            Paragraph(
                "• " + insight,
                styles["Normal"]
            )
        )

        elements.append(Spacer(1, 5))

    elements.append(Spacer(1, 15))

    # ======================================
    # DATA SOURCE INFORMATION
    # ======================================

    elements.append(
        Paragraph(
            "7. Data Source Information",
            styles["Heading2"]
        )
    )

    if "data_source" in data.columns:

        sources = data["data_source"].dropna().unique()

        source_text = ", ".join(map(str, sources))

    else:

        source_text = "Not specified"

    elements.append(
        Paragraph(
            f"Data Source: {source_text}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 10))

    elements.append(
        Paragraph(
            "This report contains analysis of the records "
            "currently selected in the dashboard. "
            "Results depend on the data source and its accuracy.",
            styles["Italic"]
        )
    )

    # Build PDF
    doc.build(elements)

    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# 3. LOAD CSV DATA
# ==========================================

FILE_PATH = "data/retro_games.csv"

if not os.path.exists(FILE_PATH):

    st.error(
        "CSV file not found. Run scraper.py first."
    )

    st.stop()


df = pd.read_csv(FILE_PATH)


if df.empty:

    st.warning(
        "No product records available."
    )

    st.stop()


# Ensure numeric columns

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

if "reviews" in df.columns:

    df["reviews"] = pd.to_numeric(
        df["reviews"],
        errors="coerce"
    )
else:

    df["reviews"] = 0


df = df.dropna(
    subset=["price", "rating"]
)

df = df[
    (df["price"] > 0) &
    (df["rating"] >= 0) &
    (df["rating"] <= 5)
]

if df.empty:

    st.warning(
        "No valid product records available."
    )

    st.stop()


# Ensure category column exists

if "category" not in df.columns:

    df["category"] = "Unknown"


# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Product Filters")

min_price = int(df["price"].min())

max_price = int(df["price"].max())

if min_price == max_price:

    price_range = (min_price, max_price)

    st.sidebar.write(
        f"Product price: ₹{min_price}"
    )

else:

    price_range = st.sidebar.slider(
        "Select Price Range (₹)",
        min_value=min_price,
        max_value=max_price,
        value=(min_price, max_price)
    )


filtered = df[
    (df["price"] >= price_range[0]) &
    (df["price"] <= price_range[1])
]


if filtered.empty:

    st.warning(
        "No products found in the selected price range."
    )

    st.stop()


# ==========================================
# 5. KPI CALCULATIONS
# ==========================================

total_products = len(filtered)

average_price = filtered["price"].mean()

average_rating = filtered["rating"].mean()

highest_price = filtered["price"].max()


# ==========================================
# 6. KPI CARDS
# ==========================================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Products",
    total_products
)

col2.metric(
    "Average Price",
    f"₹{average_price:,.0f}"
)

col3.metric(
    "Average Rating",
    f"{average_rating:.2f}/5"
)

col4.metric(
    "Highest Price",
    f"₹{highest_price:,.0f}"
)


st.divider()


# ==========================================
# 7. PRODUCT INFORMATION
# ==========================================

st.subheader("Product Information")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 8. PRICE COMPARISON CHART
# ==========================================

st.subheader("Product Price Comparison")

fig1 = px.bar(
    filtered,
    x="product_name",
    y="price",
    color="category",
    title="Retro Gaming Product Prices",
    labels={
        "product_name": "Product",
        "price": "Price (INR)"
    }
)

st.plotly_chart(
    fig1,
    use_container_width=True
)


# ==========================================
# 9. RATING ANALYSIS
# ==========================================

st.subheader("Product Ratings")

fig2 = px.scatter(
    filtered,
    x="price",
    y="rating",
    size="reviews",
    color="category",
    hover_name="product_name",
    title="Price vs Rating Analysis"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# ==========================================
# 10. CATEGORY ANALYSIS
# ==========================================

st.subheader("Products by Category")

category_data = (
    filtered.groupby("category")
    .size()
    .reset_index(name="product_count")
)

fig3 = px.pie(
    category_data,
    names="category",
    values="product_count",
    title="Category Distribution"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


# ==========================================
# 11. CHEAPEST PRODUCTS
# ==========================================

st.subheader("Top 5 Cheapest Products")

cheapest = filtered.nsmallest(
    5,
    "price"
)

st.dataframe(
    cheapest[
        ["product_name", "price", "rating"]
    ],
    use_container_width=True,
    hide_index=True
)


# ==========================================
# 12. CSV DOWNLOAD
# ==========================================

st.divider()

st.subheader("📥 Download Product Data")

csv_data = filtered.to_csv(
    index=False
).encode("utf-8-sig")


st.download_button(
    label="📊 Download CSV",
    data=csv_data,
    file_name="retro_games_analysis.csv",
    mime="text/csv"
)


# ==========================================
# 13. PDF DOWNLOAD WITH ANALYSIS
# ==========================================

st.subheader("📄 Download Complete Analytics Report")

pdf_file = generate_pdf_report(filtered)


st.download_button(
    label="📄 Download PDF Report",
    data=pdf_file,
    file_name="retro_games_analytics_report.pdf",
    mime="application/pdf"
)


# ==========================================
# 14. SUCCESS MESSAGE
# ==========================================

st.success(
    "Dashboard loaded successfully!"
)
