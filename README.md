# Django Blog Project

A simple blog application built with Django.

## Features
- User authentication and registration
- Create, read, update, and delete blog posts
- User profiles with profile pictures
- Bootstrap 4 responsive design

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/django-blog.git
cd django-blog
```

2. Create and activate virtual environment:
```bash
python -m venv env
env\Scripts\activate  # On Windows
source env/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run migrations:
```bash
python manage.py migrate
```

5. Create superuser (admin):
```bash
python manage.py createsuperuser
```

6. Run development server:
```bash
python manage.py runserver
```

Visit `http://localhost:8000/` in your browser.

## Project Structure
- `Blog/` - Main blog app with posts
- `user/` - User authentication and profiles
- `project/` - Django project settings

## Technologies Used
- Django 6.0.4
- Python 3.x
- SQLite
- Bootstrap 4
- Pillow (image handling)

## License
This project is open source and available under the MIT License.
