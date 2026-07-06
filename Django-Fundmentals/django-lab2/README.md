# Django Lab 2 — Bookstore & Streaming REST API

A Django project built as part of the **ITI Python Course**. It contains two apps:

| App | Purpose |
|---|---|
| `lab1` | Bookstore — traditional Django views, templates, and authentication |
| `streaming` | Movie & Series REST API built with **Django REST Framework** |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Framework | Django 6.0 |
| REST API | Django REST Framework 3.17 |
| Database | MySQL (`library_db`) via PyMySQL |
| Image handling | Pillow |
| Auth | Django built-in auth |

---

## ⚙️ Setup & Installation

### 1. Clone the repo

```bash
git clone https://github.com/ZODIAC3al/ITI_python_course.git
cd ITI_python_course/Django-Fundmentals/django-lab2
```

### 2. Create & activate a virtual environment

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework Pillow pymysql cryptography
```

### 4. Configure the database

Create a MySQL database named `library_db` and update `BOOKSTORE/settings.py` if needed:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'library_db',
        'USER': 'root',
        'PASSWORD': '1234',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

---

## 🎬 Streaming REST API

### Models

The `streaming` app uses an **abstract base model** (`MediaBase`) so that `Movie` and `Series` share all common fields without code duplication.

```
MediaBase (abstract)
├── title          CharField
├── description    TextField
├── release_date   DateField
├── categories     ManyToManyField → Category
├── casts          ManyToManyField → Cast
└── poster_image   ImageField (upload_to='posters/')

Movie(MediaBase)   ← concrete DB table
Series(MediaBase)  ← concrete DB table (+ seasons field)

Category   ← id, name
Cast       ← id, name
```

### API Endpoints

All endpoints live under `/api/v1/`.

#### Movies

| Method | URL | Description | Status Code |
|--------|-----|-------------|-------------|
| `GET` | `/api/v1/movies/` | List all movies | 200 |
| `POST` | `/api/v1/movies/` | Create a new movie | 201 |
| `GET` | `/api/v1/movies/<pk>/` | Retrieve a movie | 200 |
| `PUT` | `/api/v1/movies/<pk>/` | **Full update** (all fields required) | 200 |
| `PATCH` | `/api/v1/movies/<pk>/` | **Partial update** (only send changed fields) | 200 |
| `DELETE` | `/api/v1/movies/<pk>/` | Delete a movie | 204 |

### Browsable API

The DRF Browsable API is available at every endpoint — just open it in your browser.

---

## 📦 Request / Response Examples

### Create a Movie — `POST /api/v1/movies/`

**Request body** (JSON):

```json
{
  "title": "Inception",
  "description": "A mind-bending sci-fi thriller.",
  "release_date": "2010-07-16",
  "category_ids": [1, 2],
  "cast_ids": [1, 2]
}
```

**Response** `201 Created`:

```json
{
  "id": 1,
  "title": "Inception",
  "description": "A mind-bending sci-fi thriller.",
  "release_date": "2010-07-16",
  "categories": ["Action", "Sci-Fi"],
  "casts": ["Leonardo DiCaprio", "Joseph Gordon-Levitt"],
  "poster_image": null
}
```

> ⭐ **Bonus**: On **read** (GET), `categories` and `casts` are displayed as their human-readable `__str__` names (e.g. `"Action"`, `"Leonardo DiCaprio"`).  
> On **write** (POST / PUT / PATCH), you pass their primary keys via `category_ids` and `cast_ids`.

### Partial Update — `PATCH /api/v1/movies/<pk>/`

Only send the fields you want to change:

```json
{
  "title": "Inception (Director's Cut)"
}
```

### Full Update — `PUT /api/v1/movies/<pk>/`

All required fields must be present:

```json
{
  "title": "Inception",
  "description": "Updated description.",
  "release_date": "2010-07-16",
  "category_ids": [1],
  "cast_ids": [1]
}
```

---

## 🗄️ Serializer Design

| Field | On Read | On Write |
|-------|---------|----------|
| `categories` | `StringRelatedField` — shows name | — |
| `category_ids` | — (write-only) | `PrimaryKeyRelatedField` — accepts PK list |
| `casts` | `StringRelatedField` — shows name | — |
| `cast_ids` | — (write-only) | `PrimaryKeyRelatedField` — accepts PK list |

---

## 🔑 Django Admin

All models are registered in the Django admin panel (`/admin/`):

- `Category` — searchable by name
- `Cast` — searchable by name
- `Movie` — filterable by category & release date, M2M widget for categories/casts
- `Series` — same as Movie + seasons count

---

## 📁 Project Structure

```
django-lab2/
├── BOOKSTORE/            # Project config
│   ├── settings.py
│   └── urls.py
├── lab1/                 # Bookstore app (templates-based)
│   ├── models.py         # Category, Book, ISBN
│   ├── views.py
│   └── urls.py
├── streaming/            # REST API app
│   ├── models.py         # Category, Cast, MediaBase, Movie, Series
│   ├── serializers.py    # MovieSerializer, SeriesSerializer, etc.
│   ├── views.py          # Function-based views (CRUD)
│   ├── urls.py           # /api/v1/movies/
│   └── admin.py
├── Templates/            # HTML templates for lab1
├── static/               # Static files
├── media/                # Uploaded poster images
└── manage.py
```

---

## ✅ Verified Test Results

All endpoints tested and confirmed working against MySQL database:

```
STEP 1: GET  /api/v1/movies/          → 200 OK  | count=0
STEP 2: POST /api/v1/movies/          → 201 Created | id=1 title=Cast Away
STEP 3: GET  /api/v1/movies/1/        → 200 OK  | title=Cast Away
STEP 4: PATCH /api/v1/movies/1/       → 200 OK  | title=Cast Away (2000)
STEP 5: PUT  /api/v1/movies/1/        → 200 OK  | desc=Updated via full PUT.
STEP 6: DELETE /api/v1/movies/1/      → 204 No Content
BONUS:  GET  /api/v1/movies/3/        → categories: ["Action","Sci-Fi"] casts: ["Leonardo DiCaprio","Joseph Gordon-Levitt"]
```
