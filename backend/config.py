import os
import urllib.parse
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'your-secret-key-change-in-production'
    JWT_EXPIRES_IN = os.environ.get('JWT_EXPIRES_IN') or '7d'
    DB_PASSWORD = os.environ.get('DB_PASSWORD') or '@He0713abcd'
    DB_PASSWORD_ENCODED = urllib.parse.quote_plus(DB_PASSWORD)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f'mysql+pymysql://root:{DB_PASSWORD_ENCODED}@localhost:3306/travel_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'connect_args': {
            'ssl': {
                'ssl_mode': 'VERIFY_IDENTITY'
            }
        }
    } if 'tidbcloud.com' in SQLALCHEMY_DATABASE_URI else {}
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
