# Upgraded Portfolio

A modern, responsive personal portfolio built with Django, designed to showcase my professional journey, technical capabilities, projects, and entrepreneurial initiatives.

The portfolio brings together my interests and experience across mechanical engineering, backend software development, education, and entrepreneurship.

## Live Website

Coming soon: [https://portsite.pythonanywhere.com/](https://portsite.pythonanywhere.com/)

## About the Project

Upgraded Portfolio is my personal professional website. It serves as a central platform for presenting my background, documenting projects, sharing technical insights, and highlighting initiatives I am building.

The website is designed with a clean, dark-themed interface and a responsive layout for desktop, tablet, and mobile devices.

## Key Features

- Personal Profile: Professional introduction, biography, and social links.
- Education & Experience: Academic background and professional journey.
- Expertise: Technical skills and areas of interest.
- Projects: Portfolio of software and engineering-related projects.
- Ventures: Overview of entrepreneurial initiatives.
- Insights: Articles and technical knowledge sharing.
- Contact: Contact form for professional enquiries.
- Resume: Online CV viewing and access.
- Admin Dashboard: A private dashboard for monitoring website content and activity.
- Django Administration: Content management through Django Admin.

## Technology Stack

- Python
- Django
- SQLite
- HTML5
- CSS3
- JavaScript
- Pillow
- WhiteNoise
- Git & GitHub

## Project Structure

UpgradedPortfolio/
├── apps/
│   ├── core/
│   ├── projects/
│   ├── ventures/
│   ├── insights/
│   └── contact/
├── config/
├── media/
├── static/
├── templates/
├── .env
├── .gitignore
├── manage.py
└── requirements.txt


## Local Development

### 1. Clone the repository

git clone https://github.com/tony123-web/upgraded-portfolio.git
cd upgraded-portfolio

### 2. Create and activate a virtual environment

python -m venv .venv


Windows:
.venv\Scripts\activate

### 3. Install dependencies


pip install -r requirements.txt


### 4. Configure environment variables

Create a `.env` file in the project root and configure the required environment variables.

Never commit your secret key or other private credentials.

### 5. Apply migrations

python manage.py migrate

### 6. Create an administrator account

python manage.py createsuperuser

### 7. Run the development server

python manage.py runserver

Visit:

- Website: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

## Project Status

Actively developed. Deployment and further improvements are ongoing.

## Author

Armstrong Anthony

- GitHub: [@tony123-web](https://github.com/tony123-web)
- LinkedIn: [Armstrong Anthony](https://linkedin.com/in/armstrong-anthony-93a04a405)


Building. Engineering. Creating Opportunities.
