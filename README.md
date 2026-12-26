# Flask & MongoDB Assignment 3

## Features
- `/api` reads `data.json` and returns a JSON list.
- `/` displays a frontend form.
- `/submit` validates the form and inserts the data into MongoDB Atlas.
- Successful inserts redirect to `/success`.
- Validation/database errors are displayed on the same form page.

## Setup in VS Code
1. Open this folder in VS Code.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it in PowerShell: `.venv\Scripts\Activate.ps1`
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and add your MongoDB Atlas connection string.
6. In MongoDB Atlas, allow your current IP address in Network Access and create a database user.
7. Run: `python app.py`
8. Visit `http://127.0.0.1:5000/` and test the form.
9. Visit `http://127.0.0.1:5000/api` to test the JSON API.

Never upload `.env` or publish your MongoDB password. `.gitignore` excludes it.

## Submission checklist
- Include all project files.
- Add your own screenshots of `/api`, the form, successful submission, and Atlas data.
- Add your GitHub repository URL to your report.
- Put the report and project source code in the assignment folder and ZIP that folder.
