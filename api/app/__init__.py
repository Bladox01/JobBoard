from flask import Flask
from flask_cors import CORS
from flask_bcrypt import Bcrypt
from config.config import Config

bcrypt = Bcrypt()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)

    bcrypt.init_app(app)
    
    # Enregistrement des blueprints
    from app.routes.user_routes import user_bp
    from app.routes.company_routes import company_bp
    from app.routes.advertisement_routes import ad_bp
    from app.routes.application_routes import ap_bp
    
    app.register_blueprint(user_bp, url_prefix='/users')
    app.register_blueprint(company_bp, url_prefix='/companies')
    app.register_blueprint(ad_bp, url_prefix='/advertisements')
    app.register_blueprint(ap_bp, url_prefix='/applications')
    
    return app