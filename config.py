import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-core-digital-aragao-r06')
