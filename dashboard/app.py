
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ========================= PAGE CONFIG =========================
st.set_page_config(
    page_title="Banking | Banking Loan Credit Risk Analytics",
    page_icon="◈",
    layout="wide"
)

# ========================= DATA =========================
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "Loan_default_cleaned.csv"
df = pd.read_csv(DATA_FILE)

# ========================= THEME =========================
BG = "#0B1120"
CARD = "#111A2B"
CARD_ALT = "#10192A"
BORDER = "#253149"
TEXT = "#E8EEF7"
MUTED = "#91A0B8"
TEAL = "#36D6C0"
AMBER = "#F5B84B"
BLUE = "#648CFF"
RED = "#EF6A6A"

# ========================= CSS =========================
st.markdown("""
<style>
.stApp { background:#0B1120; color:#E8EEF7; }
[data-testid="stSidebar"] { background:#0F1726; border-right:1px solid #253149; }
.block-container { padding-top:1.4rem; padding-bottom:2.5rem; max-width:1700px; }
h1,h2,h3,h4 { color:#E8EEF7 !important; }
hr { border-color:#253149 !important; }

[data-testid="stMetric"] {
    background:#111A2B;
    border:1px solid #253149;
    border-radius:15px;
    padding:18px;
    min-height:120px;
}
[data-testid="stMetricLabel"] { color:#91A0B8 !important; font-weight:600; }
[data-testid="stMetricValue"] { color:#E8EEF7 !important; font-weight:700; }
[data-testid="stMetricDelta"] { color:#36D6C0 !important; }

.stButton > button {
    width:100%;
    background:#111A2B;
    color:#36D6C0;
    border:1px solid #253149;
    border-radius:10px;
    min-height:40px;
    font-weight:600;
}
.stButton > button:hover {
    background:#18243A;
    border-color:#36D6C0;
    color:#FFFFFF;
}

.stDownloadButton > button {
    background:#132C35;
    color:#36D6C0;
    border:1px solid #36D6C0;
    border-radius:10px;
    min-height:42px;
}
.stDownloadButton > button:hover {
    background:#1B4148;
    color:white;
}

div[data-testid="stPlotlyChart"] {
    background:#111A2B;
    border:1px solid #253149;
    border-radius:15px;
    padding:5px;
}
[data-testid="stDataFrame"] {
    border:1px solid #253149;
    border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

# ========================= CHART STYLE =========================
def style_chart(fig, height=380):
    fig.update_layout(
        height=height,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(color=TEXT, family="Arial", size=12),
        margin=dict(l=45, r=55, t=35, b=55),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=TEXT),
            orientation="h",
            y=-0.2
        ),
        hoverlabel=dict(bgcolor=CARD, font_color=TEXT),
        xaxis=dict(gridcolor=BORDER, linecolor=BORDER, zerolinecolor=BORDER, automargin=True),
        yaxis=dict(gridcolor=BORDER, linecolor=BORDER, zerolinecolor=BORDER, automargin=True)
    )
    return fig

# ========================= SIDEBAR =========================
with st.sidebar:
    st.html("""
    <div style="padding:8px 0 18px 0;">
        <div style="font-size:12px;color:#36D6C0;letter-spacing:3px;font-weight:700;">
            ◈ FINANCIAL ANALYTICS
        </div>
        <div style="font-size:27px;font-weight:800;color:#E8EEF7;margin-top:8px;">
            Credit Risk
        </div>
        <div style="font-size:13px;color:#91A0B8;margin-top:5px;">
            Portfolio Intelligence
        </div>
    </div>
    """)

    st.divider()
    st.markdown("### Portfolio Filters")

    purpose_list = ["All"] + sorted(df["LoanPurpose"].dropna().astype(str).unique().tolist())
    employment_list = ["All"] + sorted(df["EmploymentType"].dropna().astype(str).unique().tolist())
    education_list = ["All"] + sorted(df["Education"].dropna().astype(str).unique().tolist())

    selected_purpose = st.selectbox("Loan Purpose", purpose_list)
    selected_employment = st.selectbox("Employment Type", employment_list)
    selected_education = st.selectbox("Education", education_list)

    st.divider()
    st.markdown("#### Active Filter Summary")
    st.caption(f"Purpose: {selected_purpose}")
    st.caption(f"Employment: {selected_employment}")
    st.caption(f"Education: {selected_education}")

    st.divider()
    st.caption("DATA SOURCE")
    st.caption("Banking Loan Default Dataset")
    st.caption("Python • Pandas • Plotly • Streamlit")

# ========================= FILTER =========================
filtered_df = df.copy()

if selected_purpose != "All":
    filtered_df = filtered_df[filtered_df["LoanPurpose"] == selected_purpose]

if selected_employment != "All":
    filtered_df = filtered_df[filtered_df["EmploymentType"] == selected_employment]

if selected_education != "All":
    filtered_df = filtered_df[filtered_df["Education"] == selected_education]

# ========================= HEADER =========================
st.html("""
<div style="margin-bottom:10px;">
    <div style="font-size:11px;letter-spacing:3px;color:#36D6C0;font-weight:700;">
        BANKING / RISK MANAGEMENT
    </div>
    <div style="font-size:34px;font-weight:800;color:#E8EEF7;margin-top:7px;">
        Banking loan Credit Risk Overview
    </div>
    <div style="font-size:14px;color:#91A0B8;margin-top:7px;">
        Loan portfolio performance, borrower profile and default risk monitoring
    </div>
</div>
""")

st.divider()

# ========================= KPI CALCULATIONS =========================
total_applications = len(filtered_df)
total_defaults = int(filtered_df["Default"].sum()) if total_applications else 0
non_defaults = total_applications - total_defaults
default_rate = filtered_df["Default"].mean() * 100 if total_applications else 0
avg_score = filtered_df["CreditScore"].mean() if total_applications else 0
avg_income = filtered_df["Income"].mean() if total_applications else 0
avg_loan = filtered_df["LoanAmount"].mean() if total_applications else 0

# ========================= KPI ROW =========================
k1, k2, k3, k4 = st.columns(4, gap="medium")

with k1:
    st.metric("TOTAL APPLICATIONS", f"{total_applications:,}")
    if st.button("View Applications", key="kpi_apps"):
        st.session_state["kpi_detail"] = "applications"

with k2:
    st.metric("DEFAULT CASES", f"{total_defaults:,}")
    if st.button("View Defaults", key="kpi_defaults"):
        st.session_state["kpi_detail"] = "defaults"

with k3:
    st.metric("DEFAULT RATE", f"{default_rate:.2f}%")
    if st.button("View Risk Analysis", key="kpi_rate"):
        st.session_state["kpi_detail"] = "risk"

with k4:
    st.metric("AVG. CREDIT SCORE", f"{avg_score:.1f}")
    if st.button("View Credit Scores", key="kpi_score"):
        st.session_state["kpi_detail"] = "score"

# ========================= KPI DETAIL PANEL =========================
if "kpi_detail" in st.session_state:
    detail = st.session_state["kpi_detail"]

    with st.container(border=True):
        if detail == "applications":
            st.markdown("### Application Details")
            st.caption(f"Filtered applications: {total_applications:,}")
            st.dataframe(filtered_df.head(500), use_container_width=True)

        elif detail == "defaults":
            st.markdown("### Default Applicant Details")
            default_records = filtered_df[filtered_df["Default"] == 1]
            st.caption(f"Default records: {len(default_records):,}")
            st.dataframe(default_records.head(500), use_container_width=True)

        elif detail == "risk":
            st.markdown("### Portfolio Risk Summary")
            a, b, c = st.columns(3)
            a.metric("Default Rate", f"{default_rate:.2f}%")
            b.metric("Default Cases", f"{total_defaults:,}")
            c.metric("Non-Default Cases", f"{non_defaults:,}")

        elif detail == "score":
            st.markdown("### Credit Score Summary")
            st.metric("Average Credit Score", f"{avg_score:.2f}")
            st.dataframe(filtered_df[["CreditScore", "Default"]].head(500), use_container_width=True)

        if st.button("Close Details", key="close_detail"):
            del st.session_state["kpi_detail"]
            st.rerun()

st.divider()

# ========================= PORTFOLIO OVERVIEW =========================
left, center, right = st.columns([1.05, 1.7, 1.15], gap="large")

# ========================= DONUT =========================
with left:
    st.markdown("### Portfolio Composition")

    donut_fig = go.Figure(data=[
        go.Pie(
            labels=["Non-Default", "Default"],
            values=[non_defaults, total_defaults],
            hole=0.70,
            marker=dict(colors=[TEAL, AMBER], line=dict(color=CARD, width=3)),
            textinfo="percent",
            textposition="inside",
            textfont=dict(color=TEXT, size=13),
            hovertemplate="%{label}<br>Cases: %{value:,}<br>Share: %{percent}<extra></extra>"
        )
    ])

    donut_fig.update_layout(
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(color=TEXT),
        height=380,
        margin=dict(l=10, r=10, t=20, b=45),
        legend=dict(orientation="h", y=-0.12, x=0.5, xanchor="center")
    )

    st.plotly_chart(donut_fig, use_container_width=True, config={"displayModeBar": False})

# ========================= PURPOSE =========================
with center:
    st.markdown("### Default Rate by Loan Purpose")

    if not filtered_df.empty:
        purpose_analysis = (
            filtered_df.groupby("LoanPurpose")["Default"]
            .mean().mul(100).sort_values().reset_index()
        )
        purpose_analysis.columns = ["Loan Purpose", "Default Rate"]

        purpose_fig = px.bar(
            purpose_analysis,
            x="Default Rate",
            y="Loan Purpose",
            orientation="h",
            text="Default Rate",
            color="Default Rate",
            color_continuous_scale=[TEAL, BLUE, AMBER]
        )

        purpose_fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside",
            cliponaxis=False
        )

        purpose_fig.update_layout(
            coloraxis_showscale=False,
            xaxis_title="Default Rate (%)",
            yaxis_title="",
            xaxis_range=[0, max(purpose_analysis["Default Rate"].max() * 1.22, 1)]
        )

        st.plotly_chart(
            style_chart(purpose_fig, 380),
            use_container_width=True,
            config={"displayModeBar": False}
        )

# ========================= SNAPSHOT =========================
with right:
    st.markdown("### Portfolio Snapshot")
    st.metric("Average Income", f"{avg_income:,.0f}")
    st.metric("Average Loan Amount", f"{avg_loan:,.0f}")

    if total_applications > 0:
        emp_risk = filtered_df.groupby("EmploymentType")["Default"].mean() * 100
        purpose_risk = filtered_df.groupby("LoanPurpose")["Default"].mean() * 100

        highest_emp = emp_risk.idxmax() if not emp_risk.empty else "N/A"
        highest_purpose = purpose_risk.idxmax() if not purpose_risk.empty else "N/A"
        highest_emp_rate = emp_risk.max() if not emp_risk.empty else 0
        highest_purpose_rate = purpose_risk.max() if not purpose_risk.empty else 0

        st.html(f"""
        <div style="background:{CARD_ALT};border:1px solid {BORDER};padding:15px;border-radius:14px;margin-top:10px;">
            <div style="font-size:11px;color:{MUTED};font-weight:600;">HIGHEST DEFAULT RATE / EMPLOYMENT</div>
            <div style="font-size:20px;font-weight:700;color:{TEAL};margin-top:8px;">{highest_emp}</div>
            <div style="font-size:13px;color:{MUTED};margin-top:4px;">{highest_emp_rate:.2f}% default rate</div>
        </div>
        """)

        st.html(f"""
        <div style="background:{CARD_ALT};border:1px solid {BORDER};padding:15px;border-radius:14px;margin-top:10px;">
            <div style="font-size:11px;color:{MUTED};font-weight:600;">HIGHEST DEFAULT RATE / PURPOSE</div>
            <div style="font-size:20px;font-weight:700;color:{AMBER};margin-top:8px;">{highest_purpose}</div>
            <div style="font-size:13px;color:{MUTED};margin-top:4px;">{highest_purpose_rate:.2f}% default rate</div>
        </div>
        """)

st.divider()

# ========================= BORROWER PROFILE =========================
st.markdown("## Borrower Profile Analysis")
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("### Default Rate by Employment")

    employment_analysis = (
        filtered_df.groupby("EmploymentType")["Default"]
        .mean().mul(100).reset_index()
    )
    employment_analysis.columns = ["Employment Type", "Default Rate"]

    employment_fig = px.bar(
        employment_analysis,
        x="Employment Type",
        y="Default Rate",
        color="Default Rate",
        text="Default Rate",
        color_continuous_scale=[TEAL, BLUE, AMBER]
    )
    employment_fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
    employment_fig.update_layout(coloraxis_showscale=False, xaxis_title="Employment Type", yaxis_title="Default Rate (%)")

    st.plotly_chart(style_chart(employment_fig), use_container_width=True, config={"displayModeBar": False})

with col2:
    st.markdown("### Default Rate by Education")

    education_analysis = (
        filtered_df.groupby("Education")["Default"]
        .mean().mul(100).reset_index()
    )
    education_analysis.columns = ["Education", "Default Rate"]

    education_fig = px.bar(
        education_analysis,
        x="Education",
        y="Default Rate",
        color="Default Rate",
        text="Default Rate",
        color_continuous_scale=[TEAL, BLUE, AMBER]
    )
    education_fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
    education_fig.update_layout(coloraxis_showscale=False, xaxis_title="Education", yaxis_title="Default Rate (%)")

    st.plotly_chart(style_chart(education_fig), use_container_width=True, config={"displayModeBar": False})

# ========================= FINANCIAL ANALYSIS =========================
st.markdown("## Financial Analysis")
col3, col4 = st.columns(2, gap="large")

with col3:
    st.markdown("### Income by Default Status")
    income_fig = px.box(
        filtered_df, x="Default", y="Income", color="Default",
        color_discrete_map={0: TEAL, 1: AMBER}, points=False
    )
    income_fig.update_layout(xaxis=dict(tickvals=[0, 1], ticktext=["Non-Default", "Default"]), xaxis_title="", yaxis_title="Income")
    st.plotly_chart(style_chart(income_fig), use_container_width=True, config={"displayModeBar": False})

with col4:
    st.markdown("### Credit Score by Default Status")
    score_fig = px.box(
        filtered_df, x="Default", y="CreditScore", color="Default",
        color_discrete_map={0: TEAL, 1: AMBER}, points=False
    )
    score_fig.update_layout(xaxis=dict(tickvals=[0, 1], ticktext=["Non-Default", "Default"]), xaxis_title="", yaxis_title="Credit Score")
    st.plotly_chart(style_chart(score_fig), use_container_width=True, config={"displayModeBar": False})

# ========================= INTEREST & DTI =========================
col5, col6 = st.columns(2, gap="large")

with col5:
    st.markdown("### Interest Rate by Default")
    interest_fig = px.box(
        filtered_df, x="Default", y="InterestRate", color="Default",
        color_discrete_map={0: TEAL, 1: AMBER}, points=False
    )
    interest_fig.update_layout(xaxis=dict(tickvals=[0, 1], ticktext=["Non-Default", "Default"]), xaxis_title="", yaxis_title="Interest Rate")
    st.plotly_chart(style_chart(interest_fig), use_container_width=True, config={"displayModeBar": False})

with col6:
    st.markdown("### Debt-to-Income Ratio")
    dti_fig = px.histogram(
        filtered_df, x="DTIRatio", color="Default", nbins=30,
        color_discrete_map={0: TEAL, 1: AMBER}
    )
    dti_fig.update_layout(xaxis_title="DTI Ratio", yaxis_title="Applications")
    st.plotly_chart(style_chart(dti_fig), use_container_width=True, config={"displayModeBar": False})

# ========================= LOAN STRUCTURE =========================
st.markdown("## Loan Structure Analysis")
col7, col8 = st.columns(2, gap="large")

with col7:
    st.markdown("### Loan Amount Distribution")
    loan_fig = px.histogram(
        filtered_df, x="LoanAmount", color="Default", nbins=35,
        color_discrete_map={0: TEAL, 1: AMBER}
    )
    loan_fig.update_layout(xaxis_title="Loan Amount", yaxis_title="Applications")
    st.plotly_chart(style_chart(loan_fig), use_container_width=True, config={"displayModeBar": False})

with col8:
    st.markdown("### Default Rate by Loan Term")
    term_analysis = (
        filtered_df.groupby("LoanTerm")["Default"]
        .mean().mul(100).reset_index()
    )
    term_analysis.columns = ["Loan Term", "Default Rate"]

    term_fig = px.bar(
        term_analysis,
        x="Loan Term",
        y="Default Rate",
        color="Default Rate",
        text="Default Rate",
        color_continuous_scale=[TEAL, BLUE, AMBER]
    )
    term_fig.update_traces(texttemplate="%{text:.2f}%", textposition="outside", cliponaxis=False)
    term_fig.update_layout(coloraxis_showscale=False, xaxis_title="Loan Term", yaxis_title="Default Rate (%)")

    st.plotly_chart(style_chart(term_fig), use_container_width=True, config={"displayModeBar": False})

# ========================= DATA EXPLORER =========================
st.divider()
st.markdown("## Loan Data Explorer")
st.caption("Explore the filtered dataset. The table displays up to 1,000 records.")

st.dataframe(filtered_df.head(1000), use_container_width=True, height=400)

csv_download = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Data (CSV)",
    data=csv_download,
    file_name="credit_risk_filtered_data.csv",
    mime="text/csv"
)

# ========================= FOOTER =========================
st.divider()

st.html("""
<div style="text-align:center;padding:22px 0 10px 0;">
    <div style="color:#36D6C0;font-size:12px;letter-spacing:3px;font-weight:700;">
        ◈ BANKING CREDIT RISK ANALYTICS
    </div>
    <div style="color:#91A0B8;font-size:12px;margin-top:10px;">
        Data Analytics Portfolio Project • Python • Pandas • Streamlit • Plotly
    </div>
    <div style="color:#53627A;font-size:11px;margin-top:8px;">
        Portfolio Analytics Dashboard
    </div>
</div>
""")
