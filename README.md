# SnapClass — AI-Powered Attendance System

> A learning side project that uses face recognition and voice identification to automate classroom attendance. Built with Python, Streamlit, and Supabase.

**Live Demo:** [snapclass-azhad.streamlit.app](https://snapclass-azhad.streamlit.app) _(may be paused — see note below)_  
**Portfolio:** [azhadarshad.in](https://www.azhadarshad.in) · **LinkedIn:** [Azhad Arshad](https://www.linkedin.com/in/azhad-arshad-594b64323/)

---

## What It Does

SnapClass replaces manual roll calls with an AI-driven flow. A teacher uploads a classroom photo, and the system identifies which enrolled students are present using facial recognition. Voice-based attendance is also supported as an alternative.

**Teacher flow:**

1. Login with username/password
2. Create subjects and share a QR code for students to enroll
3. Upload one or more classroom photos → AI scans and identifies faces
4. Review the generated attendance report → confirm and save

**Student flow:**

1. Register by scanning your face via webcam (no username/password needed)
2. Optionally record your voice for voice-based attendance
3. Login anytime with Face ID
4. Enroll in subjects via code or QR scan
5. View your attendance stats per subject

---

## Tech Stack

| Layer               | Technology                                                                                 |
| ------------------- | ------------------------------------------------------------------------------------------ |
| Frontend / App      | [Streamlit](https://streamlit.io)                                                          |
| Face Detection      | [dlib](http://dlib.net) + [face_recognition](https://github.com/ageitgey/face_recognition) |
| Face Classification | scikit-learn SVM (trained on 128-D dlib embeddings)                                        |
| Voice Recognition   | [Resemblyzer](https://github.com/resemble-ai/Resemblyzer) + [librosa](https://librosa.org) |
| Database            | [Supabase](https://supabase.com) (PostgreSQL)                                              |
| Auth                | bcrypt password hashing (teachers) · Face ID biometric (students)                          |
| QR Codes            | [segno](https://github.com/heuer/segno)                                                    |
| Language            | Python 3.10+                                                                               |

---

## Project Structure

```
├── app.py                          # Entry point & screen router
├── requirements.txt
└── src/
    ├── screens/
    │   ├── home_screen.py          # Landing page (role selection)
    │   ├── teacher_screen.py       # Teacher dashboard (3 tabs)
    │   └── student_screen.py       # Student dashboard + Face ID login
    ├── components/
    │   ├── header.py               # Logo / branding components
    │   ├── footer.py               # Footer with links
    │   ├── subject_card.py         # Reusable subject card UI
    │   ├── dialog_add_photo.py     # Camera / upload dialog
    │   ├── dialog_attendance_results.py  # Review & confirm attendance
    │   ├── dialog_create_subject.py      # Create subject form
    │   ├── dialog_enroll.py        # Student enroll by code
    │   ├── dialog_share_subject.py # QR code share dialog
    │   ├── dialog_voice_attendance.py    # Voice attendance flow
    │   └── dialog_auto_enroll.py   # Auto-enroll via URL query param
    ├── pipelines/
    │   ├── face_pipeline.py        # dlib embeddings + SVM classifier
    │   └── voice_pipeline.py       # Resemblyzer speaker identification
    ├── database/
    │   ├── config.py               # Supabase client init
    │   └── db.py                   # All database operations
    └── ui/
        └── base_layout.py          # Global CSS (dark theme)
```

---

## Database Schema

```
teachers         — teacher_id, username, password (bcrypt), name
students         — student_id, name, face_embedding (128-D), voice_embedding (256-D)
subjects         — subject_id, subject_code, name, section, teacher_id
subject_students — id, student_id, subject_id  (junction table)
attendance_logs  — id, student_id, subject_id, timestamp, is_present
```

---

## How the AI Works

### Face Recognition

1. dlib's CNN detects all faces in a classroom photo
2. A 128-dimensional embedding is extracted per face
3. An SVM classifier (trained on all registered students' embeddings) predicts the student ID for each face
4. Detections above a 0.6 confidence threshold are marked present
5. The SVM retrains automatically whenever a new student registers

### Voice Recognition

1. librosa splits classroom audio by silence (top_db=30) into segments
2. Resemblyzer converts each segment into a 256-D speaker embedding
3. Cosine similarity is computed against all enrolled students' voice profiles
4. Students with similarity > 0.65 are marked present

---

## Running Locally

**Prerequisites:** Python 3.10+, a [Supabase](https://supabase.com) project with the schema above

```bash
# 1. Clone the repo
git clone https://github.com/AzhadArshad/faceRecognitionAttendence.git
cd faceRecognitionAttendence

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add Supabase credentials
mkdir -p .streamlit
cat > .streamlit/secrets.toml << EOF
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-anon-key"
EOF

# 5. Run
streamlit run app.py
```

---

## Try It (Quick Demo)

If the live demo is up, you can test the full flow in ~2 minutes:

| Step | Action                                                                                                                 |
| ---- | ---------------------------------------------------------------------------------------------------------------------- |
| 1    | **Student Portal** → let the camera scan your face → enter your name → Create Account                                  |
| 2    | **Teacher Portal** → Register → create a teacher account                                                               |
| 3    | Teacher dashboard → **Manage Subjects** → Create New Subject (e.g. code `CS101`)                                       |
| 4    | Back to **Student Portal** → login with your face → Enroll in Subject → enter `CS101`                                  |
| 5    | Back to **Teacher Portal** → **Take Attendance** → Add Photos → upload/capture a photo of yourself → Run Face Analysis |

> ⚠️ **Note on availability:** Supabase pauses free-tier databases after a period of inactivity. If the demo doesn't load data, the database is likely paused. The source code is always available on [GitHub](https://github.com/AzhadArshad).

---

## Learning Outcomes

This project was built to get hands-on experience with:

- **Computer vision** — face detection, landmark extraction, and embedding-based recognition using dlib
- **ML classifiers** — training and dynamically retraining an SVM on live data
- **Speaker recognition** — working with audio signals and neural speaker embeddings (Resemblyzer)
- **Full-stack Python** — building a complete multi-user web app with Streamlit including auth, sessions, dialogs, and real-time state
- **Backend-as-a-service** — integrating Supabase (PostgreSQL + REST API) as the data layer
- **Biometric UX** — designing a passwordless login flow using facial identity

---

## Special Thanks

Big thanks to **Shradha Khapra Maam**, **Hamza sir** and the entire [**Apna College**](https://www.apnacollege.in) team for making world-class computer science education free and accessible. This project wouldn't exist without that foundation. 💜

---

## License

This project is open source and available under the [MIT License](LICENSE).
