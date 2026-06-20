# URL Shortener API

Production-grade URL Shortener with analytics built using FastAPI, Redis, MySQL, and Docker.

## Features
- Shorten any URL with auto-generated or custom short codes
- JWT Authentication
- Click analytics tracking
- Redis caching for fast redirects
- Dockerized setup

## Tech Stack
FastAPI · Redis · MySQL · Docker · JWT

## Run Locally
```bash
docker-compose up --build
```

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /auth/register | Register user |
| POST | /auth/login | Login & get token |
| POST | /urls/shorten | Shorten a URL |
| GET | /urls/{code} | Redirect to original |
| GET | /analytics/{code} | Get click stats |