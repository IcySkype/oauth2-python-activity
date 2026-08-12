from flask import Flask
from config import Config
from models.user_model import init_db
from controllers.auth_controller import auth_bp
from controllers.user_controller import user_bp

def create_app():
    # Setting template_folder to 'views' to match your directory layout
    app = Flask(__name__, template_folder='views', static_folder='static')
    app.config.from_object(Config)

    with app.app_context():
        init_db()

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)