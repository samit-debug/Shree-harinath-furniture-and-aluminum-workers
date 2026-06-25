"""
Notes: Ye file project ki main URL configuration file hai.

Is file ka kaam:
- Browser se aane wali URL request ko correct view/app tak bhejna.
- Django sabse pehle config/settings.py me ROOT_URLCONF padhta hai.
- ROOT_URLCONF = 'config.urls' hone ki wajah se Django isi file ke urlpatterns ko use karta hai.

URL docs: https://docs.djangoproject.com/en/6.0/topics/http/urls/

Examples future ke liye:
- Function based view:
  from my_app import views
  path('', views.home, name='home')

- Class based view:
  from other_app.views import Home
  path('', Home.as_view(), name='home')

- App ke alag urls.py ko include karna:
  from django.urls import include, path
  path('blog/', include('blog.urls'))
"""

# admin Django ka built-in admin panel provide karta hai.
from django.contrib import admin

# path URL pattern banane ke kaam aata hai.
# Example: path('about/', views.about, name='about')
from django.urls import include ,path


# urlpatterns ek list hai jisme project ke URL routes rakhe jate hain.
# Jab request aati hai, Django list ke routes ko match karta hai.
urlpatterns = [
    # /admin/ URL ko Django admin site se connect karta hai.
    # Browser me http://127.0.0.1:8000/admin/ open karne par admin panel milega.
    path('admin/', admin.site.urls),
    path('', include('website.urls')),
]
