import os

# Em produção, defina SECRET_KEY no ambiente. O fallback abaixo serve
# apenas para desenvolvimento local e nunca deve ser usado em produção.
SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-only-secret-key-change-me')
DATABASE = 'database.db'
UPLOAD_FOLDER = os.path.join('statics', 'uploads')
