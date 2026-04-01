import os
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hubmart.settings')
django.setup()

User = get_user_model()

def create_admin():
    username = 'admin'
    email = 'admin@hubmart.uk'
    password = 'adminpassword123'
    
    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(username=username, email=email, password=password)
        print(f"✅ Superuser created: {email} / {password}")
    else:
        print("ℹ️ Superuser already exists.")

if __name__ == '__main__':
    create_admin()
