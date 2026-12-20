# Smart Campus Problem Reporting and Management System

A Streamlit + Python campus issue reporting application with student and admin workflows, SQLite persistence, image uploads, complaint tracking, feedback, and a LangGraph-based analysis node with an offline rule-based fallback.

## Run on Windows

1. Extract the ZIP.
2. Open the extracted `Smart_Campus` folder in VS Code.
3. Open Terminal in that folder.
4. Run:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

If LangGraph installation is taking too long or fails, install Streamlit only and run the app. The fallback analyzer will still work:

```powershell
python -m pip install streamlit
streamlit run app.py
```

## Admin login

Email: `admin@smartcampus.com`

Password: `Admin@123`

Change this demo password before using the app with real campus data. Student users can register from the login page.

## Data

SQLite database `smart_campus.db` and uploaded images in `uploads/` are created automatically in the project folder. Keep backups of these files.

## Included

- Responsive landing page with Light/Dark theme toggle
- Student registration and login
- Complaint submission with category, location, description and optional image
- AI-assisted priority and summary (LangGraph node with deterministic fallback)
- Student complaint history and status tracking
- Admin complaint overview and status updates
- Feedback and 1–5 rating after resolution
