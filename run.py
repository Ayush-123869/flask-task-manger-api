import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from app import create_app
from app.extensions import db

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        from app import models
        # Create database tables if they don't exist
        db.create_all()
        
    app.run(debug=True)
