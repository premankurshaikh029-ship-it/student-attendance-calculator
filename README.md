# AttendEase — Student Attendance Calculator

A responsive attendance website built mainly with **Python (Flask)**. Python handles routing, sample records, input validation, percentage calculations and eligibility decisions. HTML creates the page, CSS styles it, and a small JavaScript file provides table search.

## Features
- Demo student names, departments, roll numbers and subject names
- Add and delete attendance records
- Calculate attendance percentage automatically
- Check eligibility using a 75% threshold
- Search student records
- Responsive design for mobile and desktop

## Project structure

```text
student_attendance_website/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Run on your computer
1. Install Python 3.9 or newer.
2. Extract this ZIP and open a terminal in the `student_attendance_website` folder.
3. Create a virtual environment (recommended):

   **Windows:**
   ```bash
   python -m venv venv
   venv\\Scripts\\activate
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the website:
   ```bash
   python app.py
   ```
6. Visit `http://127.0.0.1:5000` in your browser.

## Upload to GitHub
1. Sign in at https://github.com and click **New repository**.
2. Name it `student-attendance-calculator` and create it.
3. Open the repository and choose **Add file → Upload files**.
4. Extract this ZIP. Upload `app.py`, `requirements.txt`, `README.md`, and both folders (`templates` and `static`) with their files inside.
5. Click **Commit changes**.

## Run online (GitHub + Render)
GitHub stores the source code; **GitHub Pages cannot run a Python Flask server**. To publish this dynamic website:
1. Push the project to GitHub.
2. Sign in at https://render.com and connect your GitHub account.
3. Choose **New → Web Service**, then select this repository.
4. Choose the Python runtime.
5. Set **Build Command** to `pip install -r requirements.txt`.
6. Set **Start Command** to `gunicorn app:app`.
7. Deploy and open the URL Render provides.

## Attendance formula
`Attendance percentage = (Classes attended / Total classes) × 100`

The sample eligibility threshold is 75%. Follow your institution's official attendance policy.

## Important demo limitation
Records are stored in a Python list, so additions and deletions reset when the server restarts. This is a starter project, not a permanent database. A production system should use SQLite or PostgreSQL and add authentication. Change `app.secret_key` to a secure environment variable before public deployment.
