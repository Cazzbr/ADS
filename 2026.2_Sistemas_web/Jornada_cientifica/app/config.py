import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'd99ef87b07db3dc68b1a50a1dfa52b14'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///sistema.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
