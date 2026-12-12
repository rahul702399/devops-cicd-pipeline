
from flask import Flask, jsonify

def create_app():

    app = Flask(__name__)

    @app.route("/")
    def home():
        return jsonify({
            "application": "DevOps CI/CD Pipeline",
            "developer": "Rahul Saini",
            "status": "Running",
            "message": "Application deployed successfully!"
        })

    @app.route("/health")
    def health():
        return jsonify({
            "status": "healthy"
        }), 200

    @app.route("/version")
    def version():
        return jsonify({
            "version": "1.0.0"
        })

    return app
