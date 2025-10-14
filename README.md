# My Site

## Project Overview
This is a Django-based web application designed for blogging. The project allows users to create, read, and manage blog posts. It includes features such as:
- A responsive design for viewing posts.
- A user-friendly interface for managing stored posts.
- Dynamic templates for rendering content.

## Features
- **Blog Management**: Create, edit, and delete blog posts.
- **Stored Posts**: Save posts for later reading.
- **Responsive Design**: Optimized for various devices.

## Prerequisites
- Python 3.13+
- Node.js (for managing static files, if applicable)
- UV package manager (for dependency management)

## Installation
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd my_site
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Apply migrations:
   ```bash
   uv shell
   python manage.py migrate
   ```

4. Run the development server:
   ```bash
   python manage.py runserver
   ```

## How to Run the Project
1. Activate the virtual environment:
   ```bash
   uv shell
   ```
2. Start the development server:
   ```bash
   python manage.py runserver
   ```
3. Open your browser and navigate to:
   ```
   http://127.0.0.1:8000
   ```

## Screenshots
_Add screenshots of the application here._

## Folder Structure
```
my_site/
├── blog/                # Blog application
├── my_site/             # Project settings
├── static/              # Static files
├── templates/           # HTML templates
├── db.sqlite3           # SQLite database
├── manage.py            # Django management script
├── requirement.txt      # Python dependencies
├── uv.lock              # UV package lock file
```

## License
This project is licensed under the MIT License.