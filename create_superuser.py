#!/usr/bin/env python
"""
Create a superuser for the Django application
"""
import os
import django
import sys

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set the Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'persona_project.settings')

# Setup Django
django.setup()

from django.contrib.auth import get_user_model

def create_superuser():
    User = get_user_model()
    
    # Check if superuser already exists
    if User.objects.filter(username='admin').exists():
        print('✅ Superuser "admin" already exists')
        return
    
    try:
        # Create superuser with all required fields
        user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123',
            name='Admin User',
            phone='1234567890',
            age=30,
            gender='M'
        )
        print('✅ Superuser "admin" created successfully!')
        print('📧 Email: admin@example.com')
        print('🔑 Password: admin123')
        
    except Exception as e:
        print(f'❌ Error creating superuser: {e}')

if __name__ == '__main__':
    create_superuser()
