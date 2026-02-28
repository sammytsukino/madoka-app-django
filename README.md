
# マギカ-DB - Django Web App

![Project Screenshot](https://res.cloudinary.com/dsy30p7gf/image/upload/v1770126869/PUELLA-SCREENCAP_zixpfi.png)

Web application built with Django and SQLite that manages data for magical girls, witches, and familiars inspired by the anime "Puella Magi Madoka Magica".

## Project Description

This project is a complete web application with REST API capabilities that allows you to create, read, update, and delete information about:

- **Magical Girls**: Main characters with their soul gem color, weapon, wish, and power level
- **Witches**: Enemies associated with magical girls, featuring barrier type and danger level
- **Familiars**: Minor creatures associated with witches


## Technologies Used

- **Backend**: Django 4.x
- **Database**: SQLite (default, can be changed)
- **Template Engine**: Django Templates (HTML)
- **Language**: Python 3.x


## Prerequisites

- Python 3.x installed
- (Recommended) Virtual environment


## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd madoka-app-django
   ```

2. **Create and activate a virtual environment (optional but recommended)**
   ```bash
   python -m venv .venv
   source .venv/Scripts/activate  # Windows
   source .venv/bin/activate      # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

   The app will be available at `http://localhost:8000`


## Project Structure

```
madoka-app-django/
├── manage.py                # Django management script
├── db.sqlite3               # SQLite database
├── requirements.txt         # Python dependencies
├── README.md                # This file
├── madokaproject/           # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── madokaapp/               # Main app
│   ├── models.py            # Models for MagicalGirl, Witch, Familiar
│   ├── views.py             # Views (CRUD logic)
│   ├── urls.py              # App routes
│   ├── forms.py             # Django forms
│   ├── templates/
│   │   └── madokaapp/
│   │       ├── index.html
│   │       ├── list_magicalgirl.html
│   │       ├── list_witch.html
│   │       ├── list_familiar.html
│   │       ├── detail_magicalgirl.html
│   │       ├── detail_witch.html
│   │       ├── detail_familiar.html
│   │       ├── form.html
│   │       ├── login.html
│   │       ├── register.html
│   │       └── ...
│   └── migrations/          # Database migrations
└── ...
```


## Main Routes

### Magical Girls

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/magicalgirl/` | List all magical girls |
| GET | `/magicalgirl/<id>/` | Detail of magical girl |
| GET/POST | `/magicalgirl/add/` | Create magical girl |
| GET/POST | `/magicalgirl/<id>/edit/` | Edit magical girl |
| POST | `/magicalgirl/<id>/delete/` | Delete magical girl |

### Witches

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/witch/` | List all witches |
| GET | `/witch/<id>/` | Detail of witch |
| GET/POST | `/witch/add/` | Create witch |
| GET/POST | `/witch/<id>/edit/` | Edit witch |
| POST | `/witch/<id>/delete/` | Delete witch |

### Familiars

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/familiar/` | List all familiars |
| GET | `/familiar/<id>/` | Detail of familiar |
| GET/POST | `/familiar/add/` | Create familiar |
| GET/POST | `/familiar/<id>/edit/` | Edit familiar |
| POST | `/familiar/<id>/delete/` | Delete familiar |


## Web Interface Routes

| Route | Description |
|-------|-------------|
| `/` | Home page |
| `/magicalgirl/` | List of magical girls |
| `/magicalgirl/<id>/` | Magical girl detail page |
| `/magicalgirl/add/` | Create magical girl |
| `/magicalgirl/<id>/edit/` | Edit magical girl |
| `/magicalgirl/<id>/delete/` | Delete magical girl |
| `/witch/` | List of witches |
| `/witch/<id>/` | Witch detail page |
| `/witch/add/` | Create witch |
| `/witch/<id>/edit/` | Edit witch |
| `/witch/<id>/delete/` | Delete witch |
| `/familiar/` | List of familiars |
| `/familiar/<id>/` | Familiar detail page |
| `/familiar/add/` | Create familiar |
| `/familiar/<id>/edit/` | Edit familiar |
| `/familiar/<id>/delete/` | Delete familiar |


## Data Models

### MagicalGirl

- `name` (CharField, required): Name of the magical girl
- `soul_gem_color` (CharField, required): Color of the soul gem
- `weapon` (CharField, required): Weapon type (Bow, Spear, Sword, Gun, Shield, Other)
- `wish` (TextField): The wish granted
- `is_witch` (BooleanField): Whether transformed into a witch
- `power_level` (IntegerField): Power level

### Witch

- `name` (CharField, required): Name of the witch
- `barrier_type` (CharField): Type of barrier
- `danger_level` (IntegerField): Danger level
- `defeated` (BooleanField): Whether the witch has been defeated
- `magical_girl` (ForeignKey): Associated magical girl
- `first_appearance` (DateField): First appearance date
- `last_seen` (DateField): Last sighting date

### Familiar

- `name` (CharField, required): Name of the familiar
- `witch` (ForeignKey, required): Associated witch
- `type` (CharField): Type of creature
- `strength` (IntegerField): Strength level
- `is_evolved` (BooleanField): Whether it has evolved


## Key Features

- Complete CRUD operations for all three entity types
- Data validation in Django models and forms
- Relationships between entities (Witch → MagicalGirl, Familiar → Witch)
- Web interface with Django templates
- User authentication (login/register)
- Error handling and validation
- Duplicate name prevention


## Author

Made with ♡ by SAMMYTSUKINO ~
