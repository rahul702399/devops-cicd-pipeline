
# Automated CI/CD Pipeline for Flask Application

## Project Overview

This project demonstrates an automated CI/CD pipeline for deploying a containerized Python Flask application.

## Technologies Used

- Python
- Flask
- Git and GitHub
- Docker
- GitHub Actions
- AWS (ECR and EC2)
- Linux

## Application Features

- Flask web application
- Health check endpoint
- Version endpoint
- Automated application tests using Pytest

## Project Structure

```text
devops-cicd-pipeline/
├── app/
│   └── __init__.py
├── docker/
├── docs/
├── screenshots/
├── tests/
│   └── test_app.py
├── .gitignore
├── README.md
├── requirements.txt
└── run.py
```

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Health check |
| `/version` | Application version |

## Project Status

Initial Flask application and automated tests are implemented.

Further stages will integrate Docker, GitHub Actions, AWS ECR, EC2 deployment, and security scanning.
