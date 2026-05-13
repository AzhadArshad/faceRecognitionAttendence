import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home


def home_screen():

    header_home()
    style_background_home()
    style_base_layout()

    st.markdown('''
<div style="background:linear-gradient(135deg,rgba(124,58,237,0.08),rgba(236,72,153,0.05));border:1px solid rgba(255,255,255,0.07);border-radius:24px;padding:32px 36px;margin-bottom:28px;">

<p style="color:#A78BFA;font-family:Space Grotesk,sans-serif;font-size:0.72rem;font-weight:600;letter-spacing:3px;text-transform:uppercase;margin:0 0 8px 0;">🧪 Learning Side Project</p>
<h3 style="color:#F1F5F9;font-family:Space Grotesk,sans-serif;font-size:1.25rem;font-weight:700;margin:0 0 10px 0;">Built to Learn. Shared to Inspire.</h3>
<p style="color:#64748B;font-family:Space Grotesk,sans-serif;font-size:0.88rem;line-height:1.75;margin:0 0 20px 0;">SnapClass is a hands-on learning project exploring the intersection of AI, computer vision, and real-world web apps. Not a commercial product — just a developer having fun solving a real problem.</p>

<p style="color:#94A3B8;font-family:Space Grotesk,sans-serif;font-size:0.78rem;font-weight:600;letter-spacing:2px;text-transform:uppercase;margin:0 0 10px 0;">Tech Stack</p>
<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px;">
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">🐍 Python</div>
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">⚡ Streamlit</div>
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">🤖 dlib + face_recognition</div>
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">🧠 scikit-learn SVM</div>
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">🎙️ Resemblyzer + librosa</div>
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">🗄️ Supabase + PostgreSQL</div>
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">🔐 bcrypt Auth</div>
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);padding:5px 14px;border-radius:10px;font-size:0.8rem;font-family:Space Grotesk,sans-serif;color:#94A3B8;">📷 QR Code (segno)</div>
</div>

<div style="background:rgba(234,179,8,0.07);border:1px solid rgba(234,179,8,0.2);border-radius:14px;padding:12px 18px;margin-bottom:20px;display:flex;align-items:flex-start;gap:12px;">
<span style="font-size:1.2rem;flex-shrink:0;margin-top:1px;">⚠️</span>
<p style="margin:0;color:#FCD34D;font-family:Space Grotesk,sans-serif;font-size:0.82rem;line-height:1.65;">Supabase pauses inactive free-tier databases, so this live demo may not always be operational. The full source code is always available on <a href="https://github.com/AzhadArshad" target="_blank" style="color:#A78BFA;font-weight:600;text-decoration:none;">GitHub @AzhadArshad</a>.</p>
</div>

<div style="margin-bottom:20px;">
<p style="color:#94A3B8;font-family:Space Grotesk,sans-serif;font-size:0.78rem;font-weight:600;letter-spacing:2px;text-transform:uppercase;margin:0 0 14px 0;">🚀 Try It Yourself</p>
<div style="display:flex;flex-direction:column;gap:10px;">
<div style="display:flex;align-items:flex-start;gap:14px;">
<div style="background:linear-gradient(135deg,#7C3AED,#6366F1);color:white;font-family:Space Grotesk,sans-serif;font-size:0.78rem;font-weight:700;border-radius:8px;padding:3px 10px;flex-shrink:0;margin-top:1px;">01</div>
<p style="margin:0;color:#64748B;font-family:Space Grotesk,sans-serif;font-size:0.85rem;line-height:1.6;"><b style="color:#CBD5E1;">Register as a Student</b> — go to the Student Portal, let the camera scan your face, enter your name and create a profile.</p>
</div>
<div style="display:flex;align-items:flex-start;gap:14px;">
<div style="background:linear-gradient(135deg,#7C3AED,#6366F1);color:white;font-family:Space Grotesk,sans-serif;font-size:0.78rem;font-weight:700;border-radius:8px;padding:3px 10px;flex-shrink:0;margin-top:1px;">02</div>
<p style="margin:0;color:#64748B;font-family:Space Grotesk,sans-serif;font-size:0.85rem;line-height:1.6;"><b style="color:#CBD5E1;">Register as a Teacher</b> — go to the Teacher Portal, click Register, and create a teacher account with a username and password.</p>
</div>
<div style="display:flex;align-items:flex-start;gap:14px;">
<div style="background:linear-gradient(135deg,#7C3AED,#6366F1);color:white;font-family:Space Grotesk,sans-serif;font-size:0.78rem;font-weight:700;border-radius:8px;padding:3px 10px;flex-shrink:0;margin-top:1px;">03</div>
<p style="margin:0;color:#64748B;font-family:Space Grotesk,sans-serif;font-size:0.85rem;line-height:1.6;"><b style="color:#CBD5E1;">Create a Subject</b> — from the Teacher dashboard, go to Manage Subjects and create a new subject with a code (e.g. CS101).</p>
</div>
<div style="display:flex;align-items:flex-start;gap:14px;">
<div style="background:linear-gradient(135deg,#7C3AED,#6366F1);color:white;font-family:Space Grotesk,sans-serif;font-size:0.78rem;font-weight:700;border-radius:8px;padding:3px 10px;flex-shrink:0;margin-top:1px;">04</div>
<p style="margin:0;color:#64748B;font-family:Space Grotesk,sans-serif;font-size:0.85rem;line-height:1.6;"><b style="color:#CBD5E1;">Enroll in that Subject</b> — log back in as the Student, tap Enroll in Subject and enter the subject code your teacher just created.</p>
</div>
<div style="display:flex;align-items:flex-start;gap:14px;">
<div style="background:linear-gradient(135deg,#EC4899,#BE185D);color:white;font-family:Space Grotesk,sans-serif;font-size:0.78rem;font-weight:700;border-radius:8px;padding:3px 10px;flex-shrink:0;margin-top:1px;">05</div>
<p style="margin:0;color:#64748B;font-family:Space Grotesk,sans-serif;font-size:0.85rem;line-height:1.6;"><b style="color:#CBD5E1;">Take Attendance with AI</b> — back in the Teacher dashboard, go to Take Attendance, select the subject, upload or capture a photo of yourself and hit Run Face Analysis. Watch the AI mark you present! 🎉</p>
</div>
</div>
</div>

<div style="border-top:1px solid rgba(255,255,255,0.06);padding-top:18px;">
<div style="background:rgba(236,72,153,0.07);border:1px solid rgba(236,72,153,0.16);border-radius:14px;padding:14px 18px;display:flex;align-items:center;gap:14px;">
<span style="font-size:1.5rem;flex-shrink:0;">🙏</span>
<div>
<p style="margin:0 0 3px 0;color:#F9A8D4;font-family:Space Grotesk,sans-serif;font-size:0.88rem;font-weight:700;">Special Thanks</p>
<p style="margin:0;color:#64748B;font-family:Space Grotesk,sans-serif;font-size:0.8rem;line-height:1.6;">Shradha Khapra Maam &amp; the entire <b style="color:#94A3B8;">Apna College</b> team — for making world-class CS education free and accessible to millions. This project exists because of your incredible work. 💜</p>
</div>
</div>
</div>

</div>
''', unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.header("I'm Student")
        st.markdown(
            '<p style="color:#334155; font-family:Space Grotesk,sans-serif; font-size:0.88rem; margin:-6px 0 18px 0;">Login with Face ID · View attendance</p>',
            unsafe_allow_html=True
        )
        st.image("https://i.ibb.co/844D9Lrt/mascot-student.png", width=120)
        if st.button('Student Portal', type='primary', icon=':material/arrow_outward:', icon_position='right'):
            st.session_state['login_type'] = 'student'
            st.rerun()

    with col2:
        st.header("I'm Teacher")
        st.markdown(
            '<p style="color:#334155; font-family:Space Grotesk,sans-serif; font-size:0.88rem; margin:-6px 0 18px 0;">Manage subjects · Take AI attendance</p>',
            unsafe_allow_html=True
        )
        st.image("https://i.ibb.co/CsmQQV6X/mascot-prof.png", width=145)
        if st.button('Teacher Portal', type='primary', icon=':material/arrow_outward:', icon_position='right'):
            st.session_state['login_type'] = 'teacher'
            st.rerun()

    footer_home()
