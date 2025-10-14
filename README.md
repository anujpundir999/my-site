# MY FIRST DJANGO SITE

**This was my first Django project, built to learn and implement modern web design principles using Django 5.2+ and Tailwind CSS.**

A modern, responsive Django blog application featuring a clean design, comment system, and intuitive user interface.

## ✨ Features

### 🎨 Modern Design
- **Contemporary UI** with Tailwind CSS styling
- **Responsive layout** that works on all devices
- **Smooth animations** and hover effects

### 📖 Blog Management
- **Create, edit, and delete** blog posts
- **Read Later** blog posts
- **Rich content** with image support
- **Tag system** for post categorization
- **SEO-friendly** URLs with slugs

### 💬 Interactive Features
- **Comment system** with modern form design
- **Save posts** for later reading
- **User-friendly navigation** with search capabilities
- **Social media integration** ready

### 🛠️ Technical Features
- **Django 5.2+** backend framework
- **SQLite** database (easily configurable for PostgreSQL)
- **UV package manager** for dependency management
- **Modern Python** practices and structure

## 🚀 Quick Start

### Prerequisites
- Python 3.13+
- UV package manager
- Modern web browser

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd my_site
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Setup database**
   ```bash
   uv shell
   python manage.py migrate
   ```

4. **Create a superuser** (optional)
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. **Visit the application**
   ```
   http://127.0.0.1:8000
   ```

## 📸 Screenshots

### Homepage
*Screenshot of the modern homepage with hero section*
![](blog/static/screenshots/homepage.png)

### Read Later Posts
*Screenshot of the read later posts listing page*
![](blog/static/screenshots/stored_posts.png)

### Post Detail
*Screenshot of individual post with comments*
![](blog/static/screenshots/post_detailed.png)

### Comment System
*Screenshot of the modern comment system*
![](blog/static/screenshots/comment_system.png)

## 🏗️ Project Structure

```
my_site/
├── blog/                    # Main blog application
│   ├── migrations/          # Database migrations
│   ├── templates/blog/      # Blog-specific templates
│   ├── static/blog/         # Blog static files (CSS, images)
│   ├── models.py           # Database models (Post, Comment, etc.)
│   ├── views.py            # View functions
│   ├── forms.py            # Django forms (CommentForm)
│   ├── urls.py             # URL patterns
│   └── admin.py            # Admin interface configuration
├── my_site/                 # Project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── templates/               # Global templates
│   ├── base.html           # Base template with navigation
│   └── 404.html            # Error page
├── static/                  # Global static files
├── uploads/                 # User uploaded files
├── db.sqlite3              # SQLite database
├── manage.py               # Django management script
├── pyproject.toml          # Project configuration
├── requirement.txt         # Python dependencies (legacy)
└── uv.lock                 # UV lock file
```


## 🔧 Configuration

### Environment Variables
Create a `.env` file for production settings:
```env
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=your-domain.com
DATABASE_URL=postgresql://user:pass@localhost/db
```

### Database
The project uses SQLite by default. For production, configure PostgreSQL:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```


**Built with ❤️ by Anuj**