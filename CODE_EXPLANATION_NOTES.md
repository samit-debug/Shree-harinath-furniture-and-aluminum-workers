# Code Explanation Notes

Ye file project ke code ko file-by-file samjhane ke liye hai. Isme bataya gaya hai ki kaunsa code kyu likha gaya, kis kaam ke liye hai, aur website chalne ke flow me uski kya role hai.

## 1. Project Ka Overall Flow

Jab browser me URL open hota hai:

```text
Browser
  -> config/urls.py
  -> website/urls.py
  -> website/views.py
  -> database/models/forms
  -> templates HTML
  -> CSS/JS/static files
  -> browser me final page
```

Important:

- Python/Django backend ka kaam karta hai.
- HTML page structure banata hai.
- CSS design banata hai.
- JavaScript interaction deta hai.
- SQLite database data store karta hai.

## 2. manage.py

File:

```text
manage.py
```

Is file ka kaam:

- Django project ke commands chalana.
- Development server start karna.
- Migration chalana.
- Superuser banana.

Important commands:

```powershell
python manage.py runserver
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

Code ka meaning:

```python
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
```

- Django ko batata hai ki settings file `config/settings.py` hai.

```python
execute_from_command_line(sys.argv)
```

- Terminal me jo command diya gaya hai, usko Django execute karta hai.

Topic:

- Python imports
- command-line arguments
- environment variable
- Django command system

## 3. config/settings.py

File:

```text
config/settings.py
```

Is file ka kaam:

- Django project ki main settings rakhna.
- Installed apps, database, templates, middleware, static files, login redirects set karna.

Important parts:

```python
BASE_DIR = Path(__file__).resolve().parent.parent
```

- Project ka root folder path banata hai.

```python
SECRET_KEY = ...
```

- Django security signing ke liye secret key.
- Production me public nahi karna chahiye.

```python
DEBUG = True
```

- Development me detailed errors dikhata hai.
- Production me `False` hona chahiye.

```python
INSTALLED_APPS = [
    ...
    'website',
]
```

- Django ko batata hai ki `website` app project ka part hai.

```python
MIDDLEWARE = [...]
```

- Request aur response ke beech security, session, auth, CSRF jaise systems chalate hain.

```python
ROOT_URLCONF = 'config.urls'
```

- Main URL file `config/urls.py` hai.

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

- SQLite database use karta hai.

```python
STATIC_URL = 'static/'
```

- CSS, JS, images ke URL prefix ke liye.

```python
LOGIN_URL = 'website:customer_login'
LOGIN_REDIRECT_URL = 'website:home'
LOGOUT_REDIRECT_URL = 'website:customer_login'
```

- Customer login gate ke default redirects.

Topic:

- Django settings
- database
- middleware
- auth redirect
- static files

## 4. config/urls.py

File:

```text
config/urls.py
```

Iska kaam:

- Project-level URL routing.

Important:

```python
path('admin/', admin.site.urls)
```

- Django admin panel URL.

```python
path('', include('website.urls'))
```

- Website app ke URLs ko main project me connect karta hai.

Topic:

- URL routing
- include()
- admin route

## 5. config/asgi.py Aur config/wsgi.py

Files:

```text
config/asgi.py
config/wsgi.py
```

Kaam:

- Deployment/server ko Django application ka entry point dena.

`wsgi.py`

- Traditional Python web server ke liye.

`asgi.py`

- Async server, WebSocket, modern async features ke liye.

Learning stage me tum inhe usually edit nahi karte.

## 6. website/apps.py

File:

```text
website/apps.py
```

Kaam:

- Django app configuration.

```python
class WebsiteConfig(AppConfig):
    name = 'website'
```

- Django ko batata hai ki app ka Python path `website` hai.

## 7. website/models.py

File:

```text
website/models.py
```

Is file me database tables define kiye gaye hain.

### Service model

Use:

- Home page services cards ke liye.

Fields:

```python
title
description
icon
sort_order
is_active
```

Meaning:

- `title`: service ka naam.
- `description`: service explanation.
- `icon`: short text/icon label.
- `sort_order`: kis order me dikhana hai.
- `is_active`: website par show karna hai ya nahi.

### ProductCategory model

Use:

- Products ko group karne ke liye.

Examples:

- Furniture Items
- Aluminium Work
- Custom Projects

Fields:

```python
name
slug
description
sort_order
is_active
```

`slug`:

- URL/category filter ke liye use hota hai.
- Example: `furniture-items`

### Product model

Use:

- Bed, sofa, aluminium door, sliding window jaise items store karna.

Important:

```python
category = models.ForeignKey(ProductCategory, ...)
```

- Har product kisi category se connected hai.
- Ye database relation hai.

Fields:

```python
name
description
material
use_area
is_featured
is_active
sort_order
```

### TeamContact model

Use:

- Rajesh Rai, Vikas Rai, Rakesh Rai contact details show karna.

Fields:

```python
name
role
phone
sort_order
is_active
```

### ContactLead model

Use:

- Customer contact form se enquiry database me save hoti hai.

Fields:

```python
name
phone
service_needed
message
is_read
created_at
```

Topic:

- Django model
- database table
- ForeignKey relation
- ordering
- __str__()

## 8. website/admin.py

File:

```text
website/admin.py
```

Iska kaam:

- Models ko Django admin panel me register karna.

Admin panel:

```text
http://127.0.0.1:8000/admin/
```

Registered models:

- Service
- ProductCategory
- Product
- TeamContact
- ContactLead

Important options:

```python
list_display
list_filter
search_fields
list_editable
```

Meaning:

- `list_display`: admin list me kaunse columns dikhne hain.
- `list_filter`: side filters.
- `search_fields`: search box me kaunse fields search honge.
- `list_editable`: list page se direct edit.

Topic:

- Django admin
- content management
- owner control

## 9. website/forms.py

File:

```text
website/forms.py
```

Forms user se data lene ke liye hain.

### ContactLeadForm

Use:

- Contact form ka data database me save karna.

Based on:

```python
ContactLead
```

Fields:

- name
- phone
- service_needed
- message

### CustomerRegisterForm

Use:

- Customer account create karna.

Fields:

- full_name
- email
- password

Important:

```python
clean_email()
```

- Check karta hai ki same email already registered na ho.

### CustomerEmailLoginForm

Use:

- Customer ko email/password se login karna.

Fields:

- email
- password

Topic:

- Django forms
- validation
- widgets
- password input
- email input

## 10. website/views.py

File:

```text
website/views.py
```

Views backend logic hain. Browser request yahin handle hoti hai.

### DEFAULT_SERVICES, DEFAULT_CATEGORIES, DEFAULT_CONTACTS

Use:

- Agar database empty ho to website blank na ho.
- Default/fallback data show ho.

### _get_services()

Use:

- Database se active services nikalna.
- Agar database empty hai to default services return karna.

### _get_categories()

Use:

- Database se active categories/products nikalna.
- Template-friendly dictionary banana.

Why template-friendly?

- Django related manager ko direct loop me problem aa sakti hai.
- Isliye view me list bana kar bhejna safer hai.

### _get_contacts()

Use:

- Active contacts database se lana.
- Empty ho to default Rajesh/Vikas/Rakesh contacts show karna.

### customer_login()

Use:

- Customer email/password login.
- Website login ke bina open nahi hoti.

Flow:

```text
POST email/password
  -> User dhoondo
  -> authenticate()
  -> login()
  -> home page
```

### customer_register()

Use:

- Customer account create karna.

Flow:

```text
POST full_name/email/password
  -> form validate
  -> User.objects.create_user()
  -> login()
  -> home page
```

### customer_logout()

Use:

- Customer ko logout karna.

### owner_login()

Use:

- Owner/admin login.
- Sirf `is_staff=True` user owner dashboard me ja sakta hai.

### owner_logout()

Use:

- Owner/admin logout.

### home()

Decorator:

```python
@login_required(login_url="website:customer_login")
```

Meaning:

- Customer login ke bina home page open nahi hoga.

Use:

- Home page data load karna.
- Contact form save karna.

### product_list()

Decorator:

```python
@login_required(login_url="website:customer_login")
```

Use:

- Product listing page.
- Category filter support.

URL:

```text
/products/
/products/?category=furniture-items
```

### product_detail()

Use:

- Single product detail page.

```python
get_object_or_404(...)
```

- Product na mile to 404 page.

### owner_dashboard()

Decorator:

```python
@user_passes_test(_is_owner, login_url="website:owner_login")
```

Meaning:

- Sirf owner/staff account dashboard dekh sakta hai.

Topic:

- Django views
- authentication
- login_required
- user_passes_test
- database queries
- POST request handling
- redirects
- messages

## 11. website/urls.py

File:

```text
website/urls.py
```

Routes:

```text
/login/                 -> customer login
/register/              -> customer register
/logout/                -> customer logout
/                       -> home page
/products/              -> product list
/products/<id>/         -> product detail
/owner-login/           -> owner login
/owner-logout/          -> owner logout
/owner/                 -> owner dashboard
```

Important:

```python
name='customer_login'
```

- Named URL templates me use hota hai:

```django
{% url 'website:customer_login' %}
```

Topic:

- route mapping
- named URLs
- int path converter

## 12. home.html

File:

```text
website/templates/website/home.html
```

This is main customer website page.

Important:

```django
{% load static %}
```

- CSS/JS/images use karne ke liye.

```html
<link rel="stylesheet" href="{% static 'website/css/style.css' %}">
<script src="{% static 'website/js/main.js' %}" defer></script>
```

- CSS aur JS connect karte hain.

Sections:

- Header/navigation
- Hero
- Services
- Catalog
- Showcase
- Quality
- Estimate calculator
- Process
- FAQ/testimonials
- Contact form
- Footer
- Quick actions

Important template loops:

```django
{% for service in services %}
```

- Database services ko cards me show karta hai.

```django
{% for category in categories %}
```

- Product categories show karta hai.

```django
{% for product in category.products %}
```

- Products ko clickable tags banata hai.

Contact form:

```django
{% csrf_token %}
{{ contact_form.name }}
{{ contact_form.phone }}
```

- CSRF security.
- Django form fields render.

Topic:

- HTML
- Django template syntax
- loops
- conditionals
- URL tags
- forms

## 13. customer_login.html

File:

```text
website/templates/website/customer_login.html
```

Use:

- Customer email/password login page.

Important:

```django
{{ form.email }}
{{ form.password }}
```

- Login form fields.

```html
<input type="hidden" name="next" value="{{ next }}">
```

- Login ke baad user ko original requested page par bhejne ke liye.

Topic:

- login form
- hidden input
- messages

## 14. customer_register.html

File:

```text
website/templates/website/customer_register.html
```

Use:

- Customer account create karna.

Fields:

- full name
- email
- password

Errors:

```django
{{ form.email.errors }}
```

- Agar email already registered hai to error show karta hai.

## 15. login.html

File:

```text
website/templates/website/login.html
```

Use:

- Owner/admin login.

Important:

- Ye customer login nahi hai.
- Owner dashboard aur admin panel ke liye hai.

Owner credentials:

```text
Username: owner
Password: Owner@12345
```

## 16. owner_dashboard.html

File:

```text
website/templates/website/owner_dashboard.html
```

Use:

- Owner ko management summary aur admin shortcuts dena.

Shows:

- total leads
- unread leads
- service count
- product count
- latest enquiries

Admin shortcuts:

- Add Product
- Manage Products
- Manage Categories
- Manage Services
- Manage Contacts
- View Enquiries

## 17. product_list.html

File:

```text
website/templates/website/product_list.html
```

Use:

- Products list page.
- Category filter.

Important:

```django
{% for product in products %}
```

- Product cards render karta hai.

```django
{% url 'website:product_detail' product.id %}
```

- Product detail page link.

Topic:

- listing page
- query filtering
- product card

## 18. product_detail.html

File:

```text
website/templates/website/product_detail.html
```

Use:

- Single product ka detail page.

Shows:

- product name
- category
- description
- material
- use area
- status
- related products

Important:

```html
href="/?work={{ product.name|urlencode }}#contact"
```

- Product enquiry button contact form me product name prefill karne ke liye.

## 19. style.css

File:

```text
website/static/website/css/style.css
```

Use:

- Website ka full design.

Important concepts:

CSS variables:

```css
:root {
    --teal: #0f766e;
}
```

- Colors ek jagah define karke reuse.

Flexbox:

```css
display: flex;
```

- Header, buttons, nav layout.

Grid:

```css
display: grid;
```

- Cards, products, dashboard, services layout.

Responsive:

```css
@media (max-width: 640px) { ... }
```

- Mobile screen design.

Hero background:

```css
background-image:
    linear-gradient(...),
    url("../images/hero-workshop.png");
```

- Image ke upar dark overlay.

Auth page background:

- Login/register pages par same business image background.

Topic:

- selectors
- CSS variables
- flexbox
- grid
- responsive design
- hover
- fixed quick actions

## 20. main.js

File:

```text
website/static/website/js/main.js
```

Use:

- Website interactivity.

Features:

### Mobile menu

```javascript
menuButton.addEventListener("click", ...)
```

- Menu open/close.

### Showcase filter

```javascript
button.dataset.filter
card.dataset.category
```

- All/Furniture/Aluminium/Custom filters.

### Estimate calculator

```javascript
baseRate * size * finishMultiplier
```

- Rough estimate range calculate karta hai.

Topic:

- DOM
- querySelector
- event listener
- classList
- dataset
- functions
- number calculation

## 21. Migrations

Files:

```text
website/migrations/0001_initial.py
website/migrations/0002_seed_initial_data.py
```

Use:

- Database tables banana.
- Initial services/products/contacts seed karna.

Run:

```powershell
python manage.py migrate
```

## 22. Static Images

File:

```text
website/static/website/images/hero-workshop.png
```

Use:

- Website hero background.
- Furniture + aluminium visual identity.

## 23. Current Important URLs

Customer:

```text
http://127.0.0.1:8000/login/
http://127.0.0.1:8000/register/
http://127.0.0.1:8000/
http://127.0.0.1:8000/products/
```

Owner:

```text
http://127.0.0.1:8000/owner-login/
http://127.0.0.1:8000/owner/
http://127.0.0.1:8000/admin/
```

Owner login:

```text
Username: owner
Password: Owner@12345
```

## 24. Why Website Login Gate Works

Home/products views par decorator laga hai:

```python
@login_required(login_url="website:customer_login")
```

Iska result:

```text
Not logged in -> /login/?next=/
Logged in -> website open
```

Owner dashboard par:

```python
@user_passes_test(_is_owner, login_url="website:owner_login")
```

Iska result:

```text
Normal customer -> owner dashboard nahi
Owner/staff -> owner dashboard open
```

## 25. Future Me Kya Add Ho Sakta Hai

Abhi complete learning/business website hai. Future advanced features:

- email OTP verification
- forgot password
- product image upload
- order booking
- payment
- quotation PDF
- customer dashboard
- owner lead status tracking
- deployment settings

