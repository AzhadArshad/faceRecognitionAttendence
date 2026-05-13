import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    card_style = "background:linear-gradient(#111118,#111118) padding-box,linear-gradient(135deg,rgba(124,58,237,0.6),rgba(236,72,153,0.4)) border-box;border:1.5px solid transparent;padding:22px 24px 18px 24px;border-radius:20px;margin-bottom:16px;"
    h3_style = "margin:0 0 10px 0;color:#F1F5F9;font-size:1.2rem;font-family:'Space Grotesk',sans-serif;font-weight:700;letter-spacing:-0.2px;"
    meta_style = "color:#475569;margin:0 0 14px 0;font-family:'Space Grotesk',sans-serif;font-size:0.88rem;"
    badge_style = "background:rgba(124,58,237,0.15);color:#A78BFA;padding:2px 10px;border-radius:6px;font-weight:600;font-size:0.83rem;border:1px solid rgba(124,58,237,0.2);"

    html = f'<div style="{card_style}"><h3 style="{h3_style}">{name}</h3><p style="{meta_style}"><span style="{badge_style}">{code}</span>&nbsp;·&nbsp;<span style="color:#475569;">Section {section}</span></p>'

    if stats:
        stat_style = "background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:4px 14px;border-radius:10px;font-size:0.83rem;font-family:'Space Grotesk',sans-serif;color:#64748B;"
        b_style = "color:#E2E8F0;font-weight:600;"
        html += '<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:4px;">'
        for icon, label, value in stats:
            html += f'<div style="{stat_style}">{icon} <b style="{b_style}">{value}</b> {label}</div>'
        html += '</div>'

    html += '</div>'

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
