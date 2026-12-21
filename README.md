# Digital Products

A full-stack digital product catalog and subscription application with a Django API and a Next.js storefront.

## What it demonstrates

- Product catalog and user account workflows
- Subscription management and commerce data models
- Frontend-to-backend API integration
- Defensive payment handling: no unverified payment success

**Stack:** Python · Django · Django REST Framework · React · Next.js

**Status:** Portfolio application. Live payment processing is intentionally disabled until a verified gateway adapter is configured.

## Local development

1. Set `DJANGO_SECRET_KEY`; use `DJANGO_DEBUG=false` and `DJANGO_ALLOWED_HOSTS` for production.
2. Run `python manage.py migrate` and `python manage.py runserver`.
3. Run `npm install && npm run dev` in `frontend/`; set `BACKEND_URL` if Django is not at `http://127.0.0.1:8000`.

## Payments

Purchases deliberately return `503` until a verified payment-gateway adapter and credentials are configured. This prevents the previous unsafe fake-success path from granting subscriptions without bank verification.

## Developer

[Navid Vafa](https://github.com/ND-27) — Software Developer & AI Automation
