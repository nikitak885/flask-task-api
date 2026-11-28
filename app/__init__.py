from flask import Flask, app,jsonify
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
        "error": "Bad Request",
        "message": "The server cannot process the request due to malformed syntax or invalid data."
    }, 400
    

    @app.errorhandler(401)
    def unauthorized(error):
        return {
        "error": "Unauthorized",
        "message": "Authentication is missing or invalid; the user needs to log in"
    }, 401

 
    @app.errorhandler(403)
    def forbidden(error):
        return {
        "error": "Forbidden",
        "message": "The server knows who the user is, but they do not have permission to access the resource."
    }, 403

    @app.errorhandler(404)
    def not_found(error):
        return {
        "error": "Not Found",
        "message": "The requested resource or URL does not exist on the server"
    }, 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return {
        "error": "Method Not Allowed",
        "message": "The HTTP method used  is not supported for that URL."
    }, 405

    @app.errorhandler(408)
    def request_timeout(error):
        return {
        "error": "Request Timeout",
        "message": "The server timed out waiting for the client to finish sending the request."
    }, 408

    @app.errorhandler(409)
    def conflict(error):
        return {
        "error": "Conflict",
        "message": "The request conflicts with the current state of the server "
    }, 409

    @app.errorhandler(500)
    def internal_error(error):
        return {
        "error": "Internal Server Error",
        "message": "A generic catch-all error indicating an unexpected crash or bug on the server."
    }, 500

    @app.errorhandler(501)
    def not_implemented(error):
        return {
        "error": "Not Implemented",
        "message": "The server does not support the functionality required to fulfill the request"
    }, 501

    @app.errorhandler(502)
    def bad_gateway(error):
        return {
        "error": "Bad Gateway",
        "message": "A server acting as a gateway or proxy received an invalid response from an upstream server."
    }, 502

    @app.errorhandler(503)
    def service_unavailable(error):
        return {
        "error": "Service Unavailable",
        "message": "The server is temporarily unable to handle the request"
    }, 503

    @app.errorhandler(504)
    def gateway_timeout(error):
        return {
        "error": "Gateway Timeout",
        "message": "A server acting as a gateway or proxy did not receive a timely response from an upstream server."
    }, 504


    
    return app