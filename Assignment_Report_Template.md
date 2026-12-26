# Assignment 3 – Flask & MongoDB

**Name:** Manish Shinde

**GitHub repository:** https://github.com/manishshinde918-png/Flask_and_MongoDB_Manish

## Objective

Build a Flask application with a JSON API route and a frontend form that stores submitted data in MongoDB Atlas, with success and error handling.

## Task 1: JSON API Route

The `/api` route reads a JSON list from `data.json` and returns it using Flask's `jsonify()` function.

The API was tested successfully in the browser and returned two records:

- Alice – Flask
- Bob – MongoDB

**Screenshot:** `Screenshots/task1_api.png`

## Task 2: Frontend Form with MongoDB Atlas

The home page contains a form for entering a name, email, and message.

Flask validates the submitted fields and inserts valid data into the configured MongoDB Atlas collection.

### Successful Submission

Test data:

- Name: Manish
- Email: manish@example.com
- Message: This is my first MongoDB test submission.

After submission, the application redirected to a page displaying:

**Data submitted successfully**

**Screenshot:** `Screenshots/task3_success.png`

### Error Handling

The application was tested with an empty name field. Flask returned HTTP status 400 and displayed:

**Please complete all fields.**

The error appeared on the same form page without redirecting to the success page.

**Screenshot:** `Screenshots/task4_error_handling.png`

### MongoDB Atlas Verification

The submitted data was successfully stored and verified in MongoDB Atlas.

- Cluster: Cluster0
- Database: flask_assignment
- Collection: submissions
- Documents: 1

**Screenshot:** `Screenshots/task5_mongodb_record.png`

### Form Page

The application's home page and input fields were tested successfully.

**Screenshot:** `Screenshots/task2_form.png`

## Commands Used

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### MongoDB Connection Test

```powershell
python -c "import app; print(app.client.admin.command('ping'))"
```

**Result:** `{'ok': 1}`

This confirmed that the Flask application successfully connected to MongoDB Atlas.

## Conclusion

The Flask application was successfully developed and tested. It provides a JSON API, accepts form submissions, stores submitted data in MongoDB Atlas, displays a success message after successful submission, and handles invalid submissions by displaying an error on the form page.