import streamlit as st
import pandas as pd

st.title("🏡 Spacez AI Review Intelligence Agent")

st.markdown(
    "Transform guest reviews into stakeholder-specific actions."
)

# ------------------------
# AI Review Analyzer
# ------------------------

st.subheader("🤖 AI Review Analyzer")

review = st.text_area(
    "Paste a guest review",
    height=120
)

# if st.button("Analyze Review"):

#     st.success("Analysis Complete")

#     st.write("### Extracted Insights")

#     st.write("Theme: Wi-Fi Connectivity")
#     st.write("Owner: Operations")
#     st.write("Severity: Medium")

#     st.write("### Recommended Action")

#     st.info(
#         "Investigate network issues and coordinate with the internet provider."
#     )

# st.divider()

if st.button("Analyze Review"):

    review_lower = review.lower()

    if "wifi" in review_lower or "wi-fi" in review_lower:
        theme = "Wi-Fi Connectivity"
        owner = "Operations"
        severity = "Medium"
        action = "Investigate network issues and coordinate with ISP."

    elif "check-in" in review_lower:
        theme = "Check-in Experience"
        owner = "Caretaker"
        severity = "High"
        action = "Review arrival coordination process."

    elif "clean" in review_lower or "dirty" in review_lower:
        theme = "Housekeeping"
        owner = "Operations"
        severity = "High"
        action = "Conduct housekeeping audit."

    elif "photo" in review_lower or "listing" in review_lower:
        theme = "Listing Accuracy"
        owner = "Business"
        severity = "Medium"
        action = "Update listing and review marketing materials."

    else:
        theme = "General Feedback"
        owner = "Business"
        severity = "Low"
        action = "Monitor guest sentiment."

    st.success("Analysis Complete")

    st.write(f"Theme: {theme}")
    st.write(f"Owner: {owner}")
    st.write(f"Severity: {severity}")

    st.info(action)

    st.caption(
        "The same review can generate different actions depending on stakeholder ownership."
    )

    st.divider()

# ------------------------
# Top Metrics
# ------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Properties Analyzed", "7")

with col2:
    st.metric("Reviews Processed", "46")

with col3:
    st.metric("Critical Issues", "4")

with col4:
    st.metric("Caretaker Alerts", "1")

st.divider()

# ------------------------
# Tabs
# ------------------------

tab1, tab2, tab3 = st.tabs(
    ["⚙️ Operations", "📈 Business", "👨‍💼 Caretakers"]
)

# ==========================
# OPERATIONS
# ==========================

with tab1:

    st.header("Operations Dashboard")

    issues = pd.DataFrame({
        "Issue": [
            "Cleanliness",
            "Wi-Fi",
            "Heating",
            "Pool Maintenance"
        ],
        "Property": [
            "Vineyard Villa",
            "Hilltop Haven",
            "Cliffside Retreat",
            "Serenity Villa"
        ],
        "Mentions": [4, 3, 4, 3],
        "Severity": [
            "High",
            "Medium",
            "High",
            "Medium"
        ]
    })

    st.subheader("Top Recurring Issues")
    st.dataframe(issues)
    issue_chart = pd.DataFrame({
        "Issue": [
            "Cleanliness",
            "Wi-Fi",
            "Heating",
            "Pool Maintenance"
        ],
        "Mentions": [4, 3, 4, 3]
    })

    st.bar_chart(
        issue_chart.set_index("Issue")
    )

    st.subheader("Recommended Actions")

    st.success(
        "Vineyard Villa: Conduct housekeeping audit and vendor review."
    )

    st.warning(
        "Hilltop Haven: Investigate recurring Wi-Fi complaints."
    )

    st.error(
        "Cliffside Retreat: Prioritize heating system repairs."
    )

# ==========================
# BUSINESS
# ==========================

with tab2:

    st.header("Business Dashboard")

    property_scores = pd.DataFrame({
        "Property": [
            "Backwater Bungalow",
            "Serenity Villa",
            "Coorg Canopy",
            "Cliffside Retreat",
            "Misty Estate",
            "Vineyard Villa",
            "Hilltop Haven"
        ],
        "Health Score": [
            86,
            82,
            71,
            71,
            67,
            56,
            54
        ]
    })

    st.subheader("Property Health Scores")
    st.dataframe(property_scores)
    st.bar_chart(
        property_scores.set_index("Property")
    )

    st.subheader("Business Insights")

    st.success(
        "Backwater Bungalow and Serenity Villa are strong performers."
    )

    st.error(
        "Vineyard Villa and Hilltop Haven are at risk due to recurring complaints."
    )

# ==========================
# CARETAKER
# ==========================

with tab3:

    st.header("Caretaker Dashboard")

    st.subheader("Top Performers")

    st.success(
        "Suresh Naik - Consistently praised for responsiveness and hospitality."
    )

    st.success(
        "Biju Thomas - Strong guest interaction feedback."
    )

    st.subheader("Pattern Alert")

    st.warning(
        """
        Lokesh Gowda

        Properties:
        - Misty Estate
        - Coorg Canopy

        Recurring issue:
        Check-in delays across multiple properties.
        """
    )

st.divider()

st.subheader("Ownership Classification")

ownership = pd.DataFrame({
    "Issue Type": [
        "Wi-Fi",
        "Housekeeping",
        "Maintenance",
        "Check-in Delays",
        "Communication",
        "Listing Accuracy",
        "Pricing"
    ],
    "Owner": [
        "Operations",
        "Operations",
        "Operations",
        "Caretaker",
        "Caretaker",
        "Business",
        "Business"
    ]
})

st.dataframe(ownership)

st.info(
    "Different stakeholders do not need different summaries; they need different decisions."
)