# Duke Vadis Photography — Django marketplace foundation

A Django foundation for a global photography, videography, animation, printing and creative-products marketplace.

## Included
- Django project split into core, accounts, catalogue, bookings and marketplace apps.
- Custom user model, seller profiles, product catalogue and service booking enquiries.
- PostgreSQL-ready configuration with SQLite fallback for local development.
- Responsive black-and-gold storefront with a polished metallic-gold visual direction.
- Django admin, health endpoint and basic tests.
- Cloudinary and Stripe environment-variable placeholders.
- Railway deployment configuration.

This is a serious foundation, not a finished production commerce platform. Payment capture, verified payment webhooks, seller payouts, shipping/tax calculation, calendar availability, Cloudinary upload endpoints, email delivery, moderation and legal compliance must be implemented and tested before accepting live transactions.

## Local setup
1. Open this folder in Visual Studio Code.
2. Create and activate a Python virtual environment.
3. Install packages: `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and set a unique `DJANGO_SECRET_KEY`.
5. Run `python manage.py migrate`, then `python manage.py createsuperuser`, then `python manage.py runserver`.
6. Open http://127.0.0.1:8000/ .

## Railway
Connect this repository and set `DATABASE_URL`, `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, allowed hosts and trusted origins. Add Cloudinary credentials as Railway variables. Never commit credentials.

Do not enable live payments until server-side webhook verification, idempotency, refunds and reconciliation are implemented and tested. Catalogue prices are indicative placeholders, not approved customer prices.
