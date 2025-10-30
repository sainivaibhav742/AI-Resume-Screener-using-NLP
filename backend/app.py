# In app.py
from flask import Flask, request, render_template, redirect, url_for
import os
from werkzeug.utils import secure_filename
from model.resume_matcher import match_resume
from database import SessionLocal, init_db
from models import ScreeningResult
import crud

# Initialize Flask app
app = Flask(__name__)
init_db()  # Initialize the database

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'pdf', 'docx'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/demo')
def demo():
    return render_template('demo.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    if 'resume' not in request.files:
        return "No file part", 400

    file = request.files['resume']
    if file.filename == '':
        return "No selected file", 400

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)

        try:
            job_description = request.form['job_description']
            result = match_resume(file_path, job_description)

            # Store result in the database using the CRUD function
            db = SessionLocal()
            crud.create_screening_result(db=db, result=result)
            db.close()

            return render_template('result.html', result=result)
        except Exception as e:
            return f"Error processing resume: {str(e)}", 500
    else:
        return "Invalid file type. Only PDF and DOCX are allowed.", 400

@app.route('/history')
def history():
    db = SessionLocal()
    results = crud.get_all_screening_results(db=db)
    db.close()
    return render_template('history.html', results=results)

if __name__ == '__main__':
    print("Starting Flask server...")
    app.run(debug=True, host='0.0.0.0', port=5001)
