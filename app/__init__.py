from flask import Flask,jsonify
from app.extensions import db
from app.routes import bp as bp
from app.config import Config


def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # Initialize extensions
    db.init_app(app)

    # Register blueprints
    app.register_blueprint(bp)

    
    @app.errorhandler(400)
    def bad_request(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 400

    @app.errorhandler(401)
    def unauthorized(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 401

 
    @app.errorhandler(403)
    def forbidden(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 403

    @app.errorhandler(404)
    def not_found(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 405

    @app.errorhandler(406)
    def not_acceptable(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 406

    @app.errorhandler(408)
    def request_timeout(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 408

    @app.errorhandler(409)
    def conflict(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 409

    @app.errorhandler(500)
    def internal_error(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 500

    @app.errorhandler(501)
    def not_implemented(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 501

    @app.errorhandler(502)
    def bad_gateway(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 502

    @app.errorhandler(503)
    def service_unavailable(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 503

    @app.errorhandler(504)
    def gateway_timeout(error):
        return {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred"
    }, 504


    with app.app_context():
        db.create_all()
    
    return app