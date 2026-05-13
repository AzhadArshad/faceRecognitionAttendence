import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
        .stApp {
            background: radial-gradient(ellipse at 30% 0%, #1A0D2E 0%, #0A0A0F 55%, #0D0A1A 100%) !important;
        }
        .stApp div[data-testid="stColumn"] {
            background: linear-gradient(145deg, #13121C, #0F0F18) !important;
            border: 1px solid rgba(124, 58, 237, 0.2) !important;
            padding: 3rem 2.5rem !important;
            border-radius: 2rem !important;
            box-shadow: 0 0 40px rgba(124, 58, 237, 0.07), inset 0 1px 0 rgba(255,255,255,0.04) !important;
            transition: border-color 0.3s ease, box-shadow 0.3s ease !important;
        }
        .stApp div[data-testid="stColumn"]:hover {
            border-color: rgba(124, 58, 237, 0.45) !important;
            box-shadow: 0 0 60px rgba(124, 58, 237, 0.14), inset 0 1px 0 rgba(255,255,255,0.06) !important;
        }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
        .stApp {
            background: #0A0A0F !important;
        }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

        /* ── Hide Streamlit chrome ── */
        #MainMenu, footer, header { visibility: hidden; }
        .block-container { padding-top: 1.5rem !important; }

        /* ── Custom scrollbar ── */
        ::-webkit-scrollbar { width: 5px; height: 5px; }
        ::-webkit-scrollbar-track { background: #0A0A0F; }
        ::-webkit-scrollbar-thumb { background: #2A2A3E; border-radius: 4px; }
        ::-webkit-scrollbar-thumb:hover { background: #7C3AED; }

        /* ── Typography ── */
        h1 {
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 3.5rem !important;
            line-height: 1.05 !important;
            margin-bottom: 0 !important;
            color: #F1F5F9 !important;
        }
        h2 {
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 2rem !important;
            line-height: 0.95 !important;
            margin-bottom: 0 !important;
            color: #F1F5F9 !important;
        }
        h3 {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 700 !important;
            color: #F1F5F9 !important;
            font-size: 1.3rem !important;
        }
        h4 {
            font-family: 'Space Grotesk', sans-serif !important;
            color: #94A3B8 !important;
            font-weight: 600 !important;
        }
        p, li {
            font-family: 'Space Grotesk', sans-serif !important;
            color: #94A3B8 !important;
        }
        label, .stMarkdown p {
            font-family: 'Space Grotesk', sans-serif !important;
            color: #94A3B8 !important;
        }
        .stSubheader > div > div {
            font-family: 'Space Grotesk', sans-serif !important;
            color: #94A3B8 !important;
            font-weight: 500 !important;
        }

        /* ── Buttons — Primary (purple gradient) ── */
        button {
            font-family: 'Space Grotesk', sans-serif !important;
            font-weight: 600 !important;
            font-size: 0.88rem !important;
            letter-spacing: 0.3px !important;
            border-radius: 12px !important;
            padding: 10px 22px !important;
            border: none !important;
            transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
            cursor: pointer !important;
        }
        button[kind="primary"] {
            background: linear-gradient(135deg, #7C3AED 0%, #6366F1 100%) !important;
            color: #FFFFFF !important;
            box-shadow: 0 4px 16px rgba(124, 58, 237, 0.45) !important;
        }
        button[kind="primary"]:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 8px 28px rgba(124, 58, 237, 0.6) !important;
        }
        button[kind="primary"]:active {
            transform: translateY(0px) scale(0.99) !important;
        }

        /* ── Buttons — Secondary (pink gradient) ── */
        button[kind="secondary"] {
            background: linear-gradient(135deg, #EC4899 0%, #BE185D 100%) !important;
            color: #FFFFFF !important;
            box-shadow: 0 4px 16px rgba(236, 72, 153, 0.4) !important;
        }
        button[kind="secondary"]:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 8px 28px rgba(236, 72, 153, 0.55) !important;
        }

        /* ── Buttons — Tertiary (dark ghost) ── */
        button[kind="tertiary"] {
            background: #111118 !important;
            color: #64748B !important;
            border: 1px solid rgba(255, 255, 255, 0.07) !important;
        }
        button[kind="tertiary"]:hover {
            background: #18182A !important;
            color: #F1F5F9 !important;
            border-color: rgba(124, 58, 237, 0.4) !important;
            transform: translateY(-1px) !important;
        }

        /* ── Text Inputs ── */
        .stTextInput input,
        .stTextInput > div > div > input {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            border-radius: 12px !important;
            color: #F1F5F9 !important;
            font-family: 'Space Grotesk', sans-serif !important;
            font-size: 0.93rem !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease !important;
        }
        .stTextInput input:focus,
        .stTextInput > div > div > input:focus {
            border-color: rgba(124, 58, 237, 0.65) !important;
            box-shadow: 0 0 0 3px rgba(124, 58, 237, 0.15) !important;
            outline: none !important;
        }
        .stTextInput input::placeholder {
            color: #334155 !important;
        }

        /* ── Selectbox ── */
        .stSelectbox > div > div,
        [data-testid="stSelectbox"] > div > div {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            border-radius: 12px !important;
            color: #F1F5F9 !important;
            font-family: 'Space Grotesk', sans-serif !important;
        }

        /* ── Divider ── */
        hr, [data-testid="stDivider"] {
            border: none !important;
            height: 1px !important;
            background: rgba(255, 255, 255, 0.06) !important;
            margin: 1.25rem 0 !important;
        }

        /* ── Alerts ── */
        [data-testid="stAlertContainer"],
        .stAlert > div {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            border-radius: 12px !important;
        }
        [data-testid="stAlertContainer"] p {
            font-family: 'Space Grotesk', sans-serif !important;
            color: #94A3B8 !important;
        }

        /* ── Container with border ── */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.07) !important;
            border-radius: 20px !important;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] > div > div {
            background: transparent !important;
        }

        /* ── Dataframe / Table ── */
        .stDataFrame {
            border: 1px solid rgba(255, 255, 255, 0.06) !important;
            border-radius: 16px !important;
            overflow: hidden !important;
        }
        [data-testid="stDataFrame"] iframe {
            border-radius: 16px !important;
        }

        /* ── Camera Input ── */
        [data-testid="stCameraInput"] > div {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.07) !important;
            border-radius: 16px !important;
            overflow: hidden !important;
        }
        [data-testid="stCameraInputButton"] {
            background: linear-gradient(135deg, #7C3AED, #6366F1) !important;
            border-radius: 10px !important;
            color: white !important;
        }

        /* ── File Uploader ── */
        [data-testid="stFileUploader"] {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.07) !important;
            border-radius: 16px !important;
            padding: 0.5rem !important;
        }
        [data-testid="stFileUploaderDropzone"] {
            background: rgba(124, 58, 237, 0.04) !important;
            border: 1.5px dashed rgba(124, 58, 237, 0.35) !important;
            border-radius: 12px !important;
            transition: all 0.2s ease !important;
        }
        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: rgba(124, 58, 237, 0.65) !important;
            background: rgba(124, 58, 237, 0.08) !important;
        }
        [data-testid="stFileUploaderDropzone"] p {
            color: #475569 !important;
        }

        /* ── Audio Input ── */
        [data-testid="stAudioInput"],
        [data-testid="stAudioInput"] > div {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.07) !important;
            border-radius: 16px !important;
        }

        /* ── Spinner ── */
        [data-testid="stSpinner"] p {
            font-family: 'Space Grotesk', sans-serif !important;
            color: #475569 !important;
        }

        /* ── Dialog / Modal ── */
        [data-testid="stDialog"] > div,
        div[role="dialog"] {
            background: #111118 !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            border-radius: 24px !important;
        }

        /* ── Code blocks ── */
        .stCode, code {
            background: #16161E !important;
            border: 1px solid rgba(255, 255, 255, 0.06) !important;
            border-radius: 10px !important;
            color: #A78BFA !important;
        }
        pre {
            background: #16161E !important;
            border-radius: 10px !important;
            border: 1px solid rgba(255, 255, 255, 0.06) !important;
        }

        /* ── Toast ── */
        [data-testid="stToast"] {
            background: #18182A !important;
            border: 1px solid rgba(124, 58, 237, 0.3) !important;
            border-radius: 14px !important;
            color: #F1F5F9 !important;
        }

        /* ── Image captions ── */
        [data-testid="stImageCaption"] {
            font-family: 'Space Grotesk', sans-serif !important;
            color: #334155 !important;
            font-size: 0.78rem !important;
        }
        </style>
    """, unsafe_allow_html=True)
