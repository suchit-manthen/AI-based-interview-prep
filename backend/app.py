from flask import Flask
from flask_cors import CORS
from routes.interview import interview_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(interview_bp, url_prefix="/api/interview")

if __name__ == "__main__":
    app.run(debug=True)
