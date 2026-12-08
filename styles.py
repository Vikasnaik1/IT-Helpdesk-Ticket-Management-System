import streamlit as st


def apply_custom_styles():
    st.markdown(
        """
        <style>
        .main {
            background-color: #f8fafc;
        }
        .stButton > button {
            border-radius: 6px;
            font-weight: 500;
            transition: all 0.2s ease;
        }
        .metric-card {
            background-color: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            padding: 18px 20px;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
            margin-bottom: 12px;
        }
        .metric-title {
            font-size: 12px;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.6px;
        }
        .metric-value {
            font-size: 28px;
            font-weight: 700;
            color: #0f172a;
            margin-top: 4px;
        }
        .metric-sub {
            font-size: 12px;
            color: #475569;
            margin-top: 2px;
        }
        .ai-box {
            background-color: #eff6ff;
            border-left: 4px solid #1d4ed8;
            padding: 14px 16px;
            border-radius: 6px;
            margin: 10px 0;
            color: #1e3a8a;
            font-size: 14px;
            line-height: 1.5;
        }
        .audit-item {
            font-size: 13px;
            color: #334155;
            padding: 6px 10px;
            border-left: 2px solid #cbd5e1;
            margin-bottom: 6px;
            background-color: #f1f5f9;
            border-radius: 0 4px 4px 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_metric_card(title, value, subtitle=""):
    sub_html = f'<div class="metric-sub">{subtitle}</div>' if subtitle else ""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
            {sub_html}
        </div>
        """,
        unsafe_allow_html=True,
    )
