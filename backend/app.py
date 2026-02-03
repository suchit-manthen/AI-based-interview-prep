from flask import Flask
from flask_cors import CORS
from routes.interview import interview_bp
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

app = Flask(__name__)
CORS(app)

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["20 per minute"]
)

app.register_blueprint(interview_bp, url_prefix="/api/interview")

if __name__ == "__main__":
    app.run(debug=True)
