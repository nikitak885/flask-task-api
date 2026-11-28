import os



class Config:
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'postgresql+psycopg2://app:app@localhost:5433/appdb',)
    SQLALCHEMY_TRACK_MODIFICATIONS = False 
    
class TestConfig:
    SQLALCHEMY_DATABASE_URL = 'sqlite:///:memory:'
    TESTING = True
    
    