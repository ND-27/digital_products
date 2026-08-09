# Digital Products

Django API with a Next.js storefront in `frontend/`.

## Local development

1. Set `DJANGO_SECRET_KEY`; use `DJANGO_DEBUG=false` and `DJANGO_ALLOWED_HOSTS` for production.
2. Run `python manage.py migrate` and `python manage.py runserver`.
3. Run `npm install && npm run dev` in `frontend/`; set `BACKEND_URL` if Django is not at `http://127.0.0.1:8000`.

## Payments

Purchases deliberately return `503` until a verified payment-gateway adapter and credentials are configured. This prevents the previous unsafe fake-success path from granting subscriptions without bank verification.
