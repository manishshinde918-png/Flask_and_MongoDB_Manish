# Assignment 3 – Flask & MongoDB

**Name:** [Your Name]  
**GitHub repository:** [Paste your repository URL]

## Objective
Build a Flask application with a JSON API route and a frontend form that stores submitted data in MongoDB Atlas, with success and error handling.

## Task 1: JSON API Route
The `/api` route reads the JSON list from `data.json` and returns it using Flask's `jsonify()` function.

**Screenshot:** [Insert screenshot showing `/api` response]

## Task 2: Frontend Form with MongoDB Atlas
The home page contains a form for name, email, and message. When submitted, Flask validates the fields and inserts the data into the configured MongoDB Atlas collection.

- On success, the application redirects to a page displaying **Data submitted successfully**.
- On error, the application displays the error on the same form page without redirecting.

**Screenshots to add:**
1. Form page in browser.
2. Successful submission page.
3. Error displayed on the form page (for example, with MongoDB URI temporarily unset).
4. MongoDB Atlas collection showing the inserted document.
5. VS Code terminal showing the application running.

## Commands used
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## Conclusion
The Flask application provides a JSON API and stores form submissions in MongoDB Atlas with success and error handling.
