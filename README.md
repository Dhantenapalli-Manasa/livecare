# LiveCare Navigator

## Run locally

From `livecarenavigator`, install the dependency, set a Django secret key, then
run database migrations and start the development server:

```powershell
python -m pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = python -c "import secrets; print(secrets.token_urlsafe(50))"
python manage.py migrate
python manage.py runserver
```

Set `DJANGO_SECRET_KEY` to a secure environment variable in deployments. Do not
commit the local database or secret key.
