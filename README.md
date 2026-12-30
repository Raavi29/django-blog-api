# Django blog API

A REST API for blog posts, built with Django REST Framework. You have to log in, and you only ever see your own posts.

## Run it

```
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/api/posts/ and log in.

| Request | What it does |
|---|---|
| `GET /api/posts/` | Your posts, 5 per page |
| `GET /api/posts/?search=word` | Search titles and content |
| `GET /api/posts/?ordering=-id` | Newest first |
| `POST /api/posts/` | Write a post |
| `PUT`, `PATCH`, `DELETE /api/posts/1/` | Change or remove your own post |

## Test it

```
python manage.py test        # 3 tests
```

Ownership is checked in two places: the list only contains your posts, and a separate permission check guards each single post.

## Before using it for real

`blog/settings.py` is set up for a laptop: debug mode is on, any host is allowed and the secret key is a placeholder. Change all three before putting it online.

## About this repo

This is a worked project based on a Tutedude course, and I am still studying it. It is coursework, not original research, and nothing here was submitted to the course.
