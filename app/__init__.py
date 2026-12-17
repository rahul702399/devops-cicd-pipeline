
from flask import Flask, jsonify


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def home():
        return jsonify({
            "application": "DevOps CI/CD Pipeline",
            "developer": "Rahul Saini",
            "status": "Running",
            "message": "🚀 Version 2.0 - Successfully deployed through automated CI/CD pipeline on AWS EC2!"
        })

    @app.route("/health")
    def health():
        return jsonify({
            "status": "healthy"
        }), 200

    @app.route("/version")
    def version():
        return jsonify({
            "version": "2.0.0"
        })

    return app
