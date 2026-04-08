from flask import Flask, send_from_directory
from flask_cors import CORS
from config import Config
from models import db
from routes.users import users_bp
from routes.places import places_bp
from routes.diaries import diaries_bp
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # 配置 CORS，允许前端跨域请求
    CORS(app, resources={
        r"/api/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"],
            "supports_credentials": True
        }
    })
    
    db.init_app(app)
    
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(places_bp, url_prefix='/api/places')
    app.register_blueprint(diaries_bp, url_prefix='/api/diaries')
    
    # 配置静态文件目录，用于提供上传的文件
    @app.route('/uploads/<filename>')
    def uploaded_file(filename):
        uploads_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
        return send_from_directory(uploads_dir, filename)
    
    with app.app_context():
        db.create_all()
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5001)
