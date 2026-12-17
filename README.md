# TextUtils – Django Text Analyzer

TextUtils is a simple web application built using Python and Django. It helps users perform different text operations quickly and easily.

I created this project to improve my understanding of Python, Django, HTML, CSS, and web development.

## Features

- Remove Punctuation
- Convert Text to Uppercase
- Character Count
- Simple and clean user interface
- Easy-to-use text input

## Technologies Used

- Python
- Django
- HTML
- CSS
- Bootstrap (if used)

## Project Structure

```text
TextUtils/
│
├── templates/
│   ├── index.html
│   ├── about.html
│   ├── analyze.html
│   ├── contact.html
│   └── contact.css
│
├── textutils/
│   ├── textutils/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   └── manage.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Rohit-Jangra4/TextUtils.git
```

### 2. Navigate to the Project

```bash
cd TextUtils/textutils
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install django python-dotenv
```

### 6. Configure Environment Variables

Create a `.env` file in the repository root directory.

Add:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True
```

Do not upload your `.env` file to GitHub.

### 7. Apply Migrations

```bash
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## Learning Goals

Through this project, I am learning:

- Django project structure
- Views and URL routing
- Templates and template inheritance
- Handling user input
- Python string operations
- Working with environment variables
- Git and GitHub

## Future Improvements

- Add more text operations
- Improve the user interface
- Add word count
- Add text download functionality
- Make the application more responsive

## Author

**Rohit Jangra**

Aspiring Backend Python Developer

- GitHub: [Rohit-Jangra4](https://github.com/Rohit-Jangra4)

---

This project is part of my journey of learning Python and Backend Development.
