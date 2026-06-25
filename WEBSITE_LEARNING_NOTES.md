# Shree Harinath Website Learning Notes

Ye notes us kaam ka record hai jo humne Django project me step by step kiya. Iska purpose hai ki tum baad me file kholkar samajh sako:

- kaunsi file kyu bani
- kaunsa code kis language ka hai
- website request ka flow kya hai
- HTML, CSS, JS, Python, Django, database ka role kya hai
- owner/admin management kaise work karta hai

## 1. Project Structure Samajhna

Project root:

```text
shree_harinath/
    manage.py
    db.sqlite3
    config/
    website/
```

`manage.py`

- Ye Django commands chalane wali file hai.
- Example:
  ```powershell
  python manage.py runserver
  python manage.py makemigrations
  python manage.py migrate
  python manage.py createsuperuser
  ```
- Ye root folder me hona chahiye, `website/` folder ke andar nahi.

`config/`

- Ye main Django project configuration folder hai.
- Isme settings, main urls, wsgi/asgi files hoti hain.

`website/`

- Ye Django app hai.
- Is app me website ke views, urls, models, admin, templates, static files hain.

## 2. Django Project Aur App Ka Difference

`config` project hai:

- global settings
- main URL connection
- database setting
- installed apps setting

`website` app hai:

- home page
- templates
- CSS/JS/images
- database models
- contact form
- owner dashboard

Simple yaad:

```text
Project = pura ghar ka main setup
App = ghar ke andar ek room/section
```

## 3. App Register Karna

File:

```text
config/settings.py
```

`INSTALLED_APPS` me ye add kiya:

```python
'website',
```

Kyu?

- Django ko batana padta hai ki `website` app project ka part hai.
- Isse Django app ke templates, models, admin, migrations ko use kar pata hai.

Topic:

- Python list
- Django app registration

## 4. View Banana

File:

```text
website/views.py
```

View ka kaam:

- Browser request receive karna
- Database se data lana
- Form submit handle karna
- Template ko data ke saath render karna

Home view:

```python
def home(request):
    return render(request, "website/home.html", context)
```

Samjho:

- `request` browser se aayi information hoti hai.
- `render()` HTML template ko response me browser ko bhejta hai.
- `context` dictionary hoti hai jisme data template ko diya jata hai.

Topic:

- Python function
- Django view
- dictionary/context
- HTTP request/response

## 5. URL Routing

App URL file:

```text
website/urls.py
```

Isme home, login, logout, owner dashboard routes add kiye:

```python
path('', views.home, name='home')
path('owner/', views.owner_dashboard, name='owner_dashboard')
path('login/', LoginView...)
path('logout/', LogoutView...)
```

Project URL file:

```text
config/urls.py
```

Isme app urls include kiye:

```python
path('', include('website.urls'))
```

Request flow:

```text
Browser URL
    -> config/urls.py
    -> website/urls.py
    -> website/views.py
    -> template HTML
    -> browser response
```

Topic:

- URL routing
- include()
- path()
- named URLs

## 6. Template Banana

File:

```text
website/templates/website/home.html
```

Template ka kaam:

- Browser me dikhne wala HTML structure banana.
- Django template tags ka use karke dynamic data show karna.

Important line:

```django
{% load static %}
```

Kyu?

- Static files jaise CSS, JS, images connect karne ke liye.

CSS link:

```html
<link rel="stylesheet" href="{% static 'website/css/style.css' %}">
```

JS link:

```html
<script src="{% static 'website/js/main.js' %}" defer></script>
```

Topic:

- HTML structure
- Django template syntax
- static files
- semantic tags: header, nav, main, section, footer

## 7. Static Files

CSS file:

```text
website/static/website/css/style.css
```

JS file:

```text
website/static/website/js/main.js
```

Image file:

```text
website/static/website/images/hero-workshop.png
```

Static file actual path aur template path:

```text
Actual CSS:
website/static/website/css/style.css

Template me:
{% static 'website/css/style.css' %}

Browser URL:
/static/website/css/style.css
```

Topic:

- CSS file linking
- JavaScript file linking
- Django static file system

## 8. CSS Design

File:

```text
website/static/website/css/style.css
```

CSS me humne banaya:

- sticky header
- brand logo style
- hero section with background image
- buttons
- service cards
- catalog cards
- showcase cards
- quality section
- process steps
- contact form layout
- login/dashboard styles
- mobile responsive design

Important CSS topics:

`display: flex`

- Items ko row/column me align karne ke liye.

`display: grid`

- Cards aur columns layout banane ke liye.

`@media`

- Mobile responsive design ke liye.

`var(--teal)`

- CSS variables/colors reuse karne ke liye.

`background-image`

- Hero section me image aur dark overlay lagane ke liye.

## 9. JavaScript Interactions

File:

```text
website/static/website/js/main.js
```

JS me humne add kiya:

1. Mobile menu toggle
2. Showcase filter
3. Estimate calculator

Mobile menu:

- Button click par nav open/close hota hai.

Filter:

- All / Furniture / Aluminium / Custom buttons se cards filter hote hain.

Estimate calculator:

- Work type, size, finish level ke hisaab se rough estimate range dikhata hai.

Topic:

- DOM selection
- event listener
- class toggle
- data attribute
- functions
- number calculation

## 10. Database Models

File:

```text
website/models.py
```

Models banaye:

`Service`

- Website services manage karne ke liye.

`ProductCategory`

- Furniture Items, Aluminium Work, Custom Projects jaise groups.

`Product`

- Bed, sofa, aluminium window, glass partition jaise catalog items.

`TeamContact`

- Rajesh Rai, Vikas Rai, Rakesh Rai contact numbers.

`ContactLead`

- Contact form se aayi customer enquiry.

Topic:

- Django model
- database table
- field types
- ForeignKey
- ordering
- __str__()

## 11. Admin Panel

File:

```text
website/admin.py
```

Admin me register kiya:

- Service
- ProductCategory
- Product
- TeamContact
- ContactLead

Kyu?

- Owner `/admin/` me login karke website ka content manage kar sake.
- Service/product/contact add, edit, delete kar sake.
- Contact enquiries read/unread mark kar sake.

Topic:

- Django admin
- ModelAdmin
- list_display
- search_fields
- list_filter

## 12. Contact Form

File:

```text
website/forms.py
```

`ContactLeadForm` banaya:

- name
- phone
- service_needed
- message

Home page form submit flow:

```text
User form fill karta hai
    -> POST request home view me jaati hai
    -> ContactLeadForm data validate karta hai
    -> valid hua to ContactLead database me save hota hai
    -> success message show hota hai
```

Security:

```django
{% csrf_token %}
```

- CSRF protection ke liye zaroori hai.

Topic:

- Django ModelForm
- POST request
- validation
- CSRF
- database save

## 13. Login System

Files:

```text
website/templates/website/login.html
website/templates/website/owner_dashboard.html
website/urls.py
config/settings.py
```

Login URL:

```text
/login/
```

Owner dashboard:

```text
/owner/
```

Admin panel:

```text
/admin/
```

`@login_required`

- Owner dashboard ko protected banata hai.
- Login ke bina user dashboard nahi dekh sakta.

Settings:

```python
LOGIN_URL = 'website:login'
LOGIN_REDIRECT_URL = 'website:owner_dashboard'
LOGOUT_REDIRECT_URL = 'website:home'
```

Topic:

- authentication
- login/logout views
- protected route
- sessions

## 14. Migrations

Commands:

```powershell
python manage.py makemigrations website
python manage.py migrate
```

Kyu?

- Models Python code hain.
- Database ko actual tables banane ke liye migrations chahiye.

Files:

```text
website/migrations/0001_initial.py
website/migrations/0002_seed_initial_data.py
```

`0002_seed_initial_data.py`

- Default services
- default products
- default contacts
- Rajesh/Vikas/Rakesh numbers

Topic:

- database schema
- migrations
- seed data

## 15. Hero Image

Generated image:

```text
website/static/website/images/hero-workshop.png
```

Use:

- Home page background me furniture + aluminium ka visual feel.
- Customer ko first screen par hi business ka type samajh aaye.

CSS:

```css
background-image:
    linear-gradient(...),
    url("../images/hero-workshop.png");
```

Topic:

- image asset
- CSS background
- overlay gradient

## 16. Advanced Website Sections

Home page me advanced sections:

`Hero`

- Business ka first impression.

`Services`

- Work categories as cards.

`Catalog`

- Furniture and aluminium product list.

`Showcase`

- Filterable work examples.

`Quality`

- Trust-building points.

`Quick Estimate`

- JavaScript calculator for rough range.

`Process`

- Customer ko kaam ka flow samjhata hai.

`Trust / FAQ`

- Common doubts clear karta hai.

`Contact`

- Phone numbers + enquiry form.

`Quick Actions`

- Call, WhatsApp, enquiry shortcuts.

## 17. Contact Numbers

Website me add:

```text
Rajesh Rai - 9794491007
Vikas Rai - 8737878916
Rakesh Rai - +91 95989 09275
```

WhatsApp quick link:

```text
https://wa.me/919794491007
```

## 18. Owner Ko Website Manage Karne Ke Liye

Superuser banana:

```powershell
python manage.py createsuperuser
```

Admin open:

```text
http://127.0.0.1:8000/admin/
```

Owner dashboard:

```text
http://127.0.0.1:8000/owner/
```

Admin me owner manage kar sakta hai:

- services
- products
- categories
- contacts
- enquiries

## 19. Important URLs

```text
Home:
http://127.0.0.1:8000/

Owner dashboard:
http://127.0.0.1:8000/owner/

Login:
http://127.0.0.1:8000/login/

Admin:
http://127.0.0.1:8000/admin/

CSS:
http://127.0.0.1:8000/static/website/css/style.css

JS:
http://127.0.0.1:8000/static/website/js/main.js
```

## 20. Verification Commands

Project check:

```powershell
python manage.py check
```

Server run:

```powershell
python manage.py runserver
```

Database migrate:

```powershell
python manage.py migrate
```

## 21. Common Mistakes Jo Humne Dekhe

`manage.py` wrong folder me tha:

- Sahi: `shree_harinath/manage.py`
- Galat: `shree_harinath/website/manage.py`

`website` app wrong jagah add ho gaya tha:

- Sahi: `INSTALLED_APPS`
- Galat: `context_processors`

`body` tag duplicate ho gaya tha:

- HTML me ek hi `<body>` hona chahiye.

Template loop error:

- Database category ka related manager directly iterable nahi tha.
- View me category ko template-friendly dict me convert kiya.

## 22. Tumne Kaunsi Languages Seekhi

Python:

- functions
- imports
- lists
- dictionaries
- classes/models

Django:

- project/app structure
- settings
- urls
- views
- templates
- static files
- models
- admin
- forms
- authentication
- migrations

HTML:

- semantic layout
- forms
- links
- sections
- details/summary

CSS:

- selectors
- variables
- flexbox
- grid
- responsive media queries
- hover states
- background images

JavaScript:

- DOM query
- click event
- class toggle
- filtering
- calculator

Database:

- SQLite
- tables
- saved enquiries
- seed data

## 23. Product Pages Complete Karna

User requirement:

```text
Product par click karne par product ka page khulna chahiye.
Baad me owner admin se data daal sake.
```

Iske liye naye routes banaye:

```text
/products/
/products/?category=furniture-items
/products/?category=aluminium-work
/products/?category=custom-projects
/products/<product_id>/
```

Files:

```text
website/views.py
website/urls.py
website/templates/website/product_list.html
website/templates/website/product_detail.html
```

`product_list` view:

- Database se active products nikalta hai.
- Category filter lagata hai agar URL me `?category=...` diya ho.
- Products page template ko data bhejta hai.

`product_detail` view:

- Ek specific product ko `id` se dhoondhta hai.
- Product ka material, use area, category, description show karta hai.
- Related products bhi dikhata hai.

Topic:

- Django query
- URL parameter
- GET query string
- get_object_or_404
- product detail page

## 24. Home Page Buttons Ko Workable Banana

Home page me buttons/cards ko real pages se connect kiya:

`View Products`

```django
{% url 'website:product_list' %}
```

Catalog product tags:

```django
{% url 'website:product_detail' product.id %}
```

Category link:

```django
{% url 'website:product_list' %}?category={{ category.slug }}
```

Showcase cards:

- Furniture cards -> furniture category page
- Aluminium cards -> aluminium category page
- Custom cards -> custom category page

Estimate section:

- `Send Estimate Requirement` contact form par le jata hai.

Quick actions:

- Call Rajesh
- WhatsApp
- Enquiry

Topic:

- clickable links
- named URL
- anchor links
- category filtering

## 25. Login Page Complete Karna

Login page:

```text
/login/
```

Template:

```text
website/templates/website/login.html
```

Owner dashboard:

```text
/owner/
```

Security behavior:

- Agar user logged in nahi hai aur `/owner/` kholta hai, Django automatically login page par bhejta hai:

```text
/login/?next=/owner/
```

Ye error nahi hai. Ye correct security hai.

Login ke liye pehle superuser banana padega:

```powershell
python manage.py createsuperuser
```

Uske baad:

```text
http://127.0.0.1:8000/login/
```

Topic:

- Django authentication
- protected route
- login redirect
- superuser

## 26. Owner Dashboard Management Shortcuts

Owner dashboard me shortcuts add kiye:

```text
/admin/website/product/add/
/admin/website/product/
/admin/website/productcategory/
/admin/website/service/
/admin/website/teamcontact/
/admin/website/contactlead/
```

Iska use:

- Add Product
- Manage Products
- Manage Categories
- Manage Services
- Manage Contacts
- View Enquiries

Owner ka actual add/edit/delete control Django admin panel me hai.

Topic:

- admin model management
- dashboard shortcuts
- content management

## 27. Final Working URL Checklist

Home:

```text
http://127.0.0.1:8000/
```

Login:

```text
http://127.0.0.1:8000/login/
```

Owner dashboard:

```text
http://127.0.0.1:8000/owner/
```

Products:

```text
http://127.0.0.1:8000/products/
```

Furniture category:

```text
http://127.0.0.1:8000/products/?category=furniture-items
```

Aluminium category:

```text
http://127.0.0.1:8000/products/?category=aluminium-work
```

Custom projects:

```text
http://127.0.0.1:8000/products/?category=custom-projects
```

Product detail example:

```text
http://127.0.0.1:8000/products/1/
```

Admin:

```text
http://127.0.0.1:8000/admin/
```

## 28. Latest Verification

Commands run:

```powershell
python manage.py check
python -m py_compile manage.py website/views.py website/urls.py website/models.py website/forms.py website/admin.py
```

Checked routes:

```text
/                         -> 200
/login/                   -> 200
/products/                -> 200
/products/?category=...   -> 200
/products/1/              -> 200
/owner/                   -> 302 to login when not logged in
```

Meaning:

- Website page works.
- Login page exists and works.
- Product list page works.
- Product category filter works.
- Product detail page works.
- Owner dashboard is protected correctly.

## 29. Customer Login Gate

Latest requirement:

```text
Customer jab tak real email/password se login nahi karega, website open nahi honi chahiye.
Owner ke liye alag admin control hona chahiye.
```

Iske liye authentication split kiya:

Customer URLs:

```text
/login/
/register/
/logout/
```

Owner URLs:

```text
/owner-login/
/owner/
/owner-logout/
/admin/
```

Important behavior:

```text
/                         -> login ke bina /login/?next=/ par redirect
/products/                 -> login ke bina /login/?next=/products/ par redirect
/products/<id>/            -> login ke bina /login/?next=/products/<id>/ par redirect
/owner/                    -> owner login ke bina /owner-login/?next=/owner/ par redirect
```

Files changed:

```text
website/forms.py
website/views.py
website/urls.py
website/templates/website/customer_login.html
website/templates/website/customer_register.html
website/templates/website/login.html
website/templates/website/home.html
website/templates/website/product_list.html
website/templates/website/product_detail.html
website/templates/website/owner_dashboard.html
website/static/website/css/style.css
```

Customer register form:

- full name
- email
- password

Customer login form:

- email
- password

Important point:

- Customer ka email hi Django `username` ke roop me save hota hai.
- Isliye login email/password se hota hai.

Topic:

- Django User model
- create_user()
- authenticate()
- login()
- logout()
- @login_required

## 30. Owner/Admin Account

Local owner/admin account banaya gaya:

```text
Username: owner
Password: Owner@12345
```

Owner login:

```text
http://127.0.0.1:8000/owner-login/
```

Owner dashboard:

```text
http://127.0.0.1:8000/owner/
```

Django admin:

```text
http://127.0.0.1:8000/admin/
```

Security note:

- Ye password local learning project ke liye hai.
- Real live website me password strong aur private rakhna chahiye.
- `db.sqlite3` GitHub par push nahi hua kyunki `.gitignore` me ignore hai.

## 31. Auth Verification

Latest verification:

```text
python manage.py check
```

Result:

```text
System check identified no issues
```

Route checks:

```text
/                  anonymous -> 302 /login/?next=/
/login/            -> 200
/register/         -> 200
customer register  -> 302 /
/                  after customer register -> 200
/products/         after customer login -> 200
/logout/           -> customer logout
/                  after logout -> 302 /login/?next=/
/owner/            anonymous -> 302 /owner-login/?next=/owner/
/owner-login/      owner credentials -> 302 /owner/
/owner/            after owner login -> 200
```

Meaning:

- Website customer login ke bina open nahi hoti.
- Customer register/login ke baad website open hoti hai.
- Owner dashboard customer se alag protected hai.
- Owner/admin account se owner dashboard open hota hai.
