import os


basedir = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    # This will grab the Postgres URL from docker-compose
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(basedir, 'moj.db')

    # Default to localhost for testing without docker, but override in prod
    AI_SERVICE_URL = os.environ.get('AI_SERVICE_URL') or 'http://localhost:5001'
    AI_SERVICE_URL = os.environ.get('AI_SERVICE_URL')
