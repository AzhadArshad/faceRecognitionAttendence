import streamlit as st


def header_home():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    st.markdown(f"""
        <div style="
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            margin-bottom: 44px;
            margin-top: 24px;
        ">
            <div style="
                background: rgba(124, 58, 237, 0.1);
                border: 1px solid rgba(124, 58, 237, 0.22);
                border-radius: 20px;
                padding: 18px 22px;
                margin-bottom: 22px;
                box-shadow: 0 0 50px rgba(124, 58, 237, 0.18);
            ">
                <img src='{logo_url}' style='height: 76px; display: block;' />
            </div>
            <h1 style="
                text-align: center;
                margin: 0;
                font-size: 4.2rem !important;
                background: linear-gradient(135deg, #C4B5FD 0%, #F8FAFC 50%, #F9A8D4 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                letter-spacing: -1.5px;
                line-height: 1 !important;
            ">SNAP<br/>CLASS</h1>
            <p style="
                color: #334155;
                font-family: 'Space Grotesk', sans-serif;
                font-size: 0.78rem;
                margin-top: 12px;
                letter-spacing: 4px;
                text-transform: uppercase;
                font-weight: 500;
            ">AI-POWERED ATTENDANCE</p>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"
    st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 14px; padding: 6px 0;">
            <div style="
                background: rgba(124, 58, 237, 0.1);
                border: 1px solid rgba(124, 58, 237, 0.2);
                border-radius: 14px;
                padding: 8px 10px;
                flex-shrink: 0;
            ">
                <img src='{logo_url}' style='height: 50px; display: block;' />
            </div>
            <div>
                <h2 style="
                    text-align: left;
                    margin: 0;
                    font-size: 1.55rem !important;
                    line-height: 1 !important;
                    background: linear-gradient(135deg, #A78BFA, #F1F5F9);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                    letter-spacing: -0.5px;
                ">SNAP<br/>CLASS</h2>
                <p style="
                    margin: 3px 0 0 0;
                    color: #334155;
                    font-size: 0.65rem;
                    font-family: 'Space Grotesk', sans-serif;
                    letter-spacing: 3px;
                    text-transform: uppercase;
                    font-weight: 500;
                ">AI ATTENDANCE</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
