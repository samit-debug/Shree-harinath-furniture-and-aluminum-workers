from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactLeadForm, CustomerEmailLoginForm, CustomerRegisterForm
from .models import ContactLead, Product, ProductCategory, Service, TeamContact


DEFAULT_SERVICES = [
    {
        "icon": "FW",
        "title": "Custom Furniture",
        "description": "Bed, sofa, chair, dining table, wardrobe, cabinet, counter, and full custom furniture work.",
    },
    {
        "icon": "AW",
        "title": "Aluminium Windows",
        "description": "Sliding windows, fixed windows, glass fitting, grill support, and premium frame finishing.",
    },
    {
        "icon": "AD",
        "title": "Aluminium Doors",
        "description": "Home, shop, office, balcony, bathroom, and partition area aluminium doors.",
    },
    {
        "icon": "GP",
        "title": "Glass Partitions",
        "description": "Office cabin, showroom, shop front, and home interior glass partition work.",
    },
    {
        "icon": "KW",
        "title": "Kitchen Work",
        "description": "Modular kitchen cabinets, storage, shelves, shutters, and aluminium kitchen fittings.",
    },
    {
        "icon": "RS",
        "title": "Repair Service",
        "description": "Repair, replacement, fitting, alignment, polishing, hardware, and maintenance work.",
    },
]


DEFAULT_CATEGORIES = [
    {
        "name": "Furniture Items",
        "slug": "furniture-items",
        "description": "Wood and board furniture for home, shop, office, and custom interior needs.",
        "products": [
            "Bed",
            "Sofa",
            "Dining Table",
            "Center Table",
            "Chair",
            "Wardrobe",
            "Cabinet",
            "TV Unit",
            "Dressing Table",
            "Bookshelf",
            "Shoe Rack",
            "Shop Counter",
            "Office Table",
            "Computer Table",
            "Kitchen Cabinet",
            "Storage Unit",
            "Wall Shelf",
            "Puja Unit",
        ],
    },
    {
        "name": "Aluminium Work",
        "slug": "aluminium-work",
        "description": "Aluminium and glass work with strong frame, clean fitting, and long life.",
        "products": [
            "Sliding Window",
            "Fixed Window",
            "Aluminium Door",
            "Bathroom Door",
            "Glass Partition",
            "Office Cabin",
            "Shop Front",
            "Balcony Frame",
            "Mosquito Net Frame",
            "Ventilator",
            "ACP Panel Work",
            "Railing Support",
        ],
    },
    {
        "name": "Custom Projects",
        "slug": "custom-projects",
        "description": "Mixed furniture and aluminium project work for complete home/shop finishing.",
        "products": [
            "Home Interior",
            "Shop Furniture",
            "Office Setup",
            "Showroom Display",
            "Kitchen Setup",
            "Repair And Maintenance",
        ],
    },
]


DEFAULT_CONTACTS = [
    {"name": "Rajesh Rai", "role": "Owner / Work Consultation", "phone": "9794491007"},
    {"name": "Vikas Rai", "role": "Aluminium Work", "phone": "8737878916"},
    {"name": "Rakesh Rai", "role": "Site Visit / Support", "phone": "+91 95989 09275"},
]


def _get_services():
    services = list(Service.objects.filter(is_active=True))
    return services or DEFAULT_SERVICES


def _get_categories():
    active_products = Product.objects.filter(is_active=True)
    categories = list(
        ProductCategory.objects.filter(is_active=True).prefetch_related(
            Prefetch("products", queryset=active_products)
        )
    )
    categories_with_products = []
    for category in categories:
        products = list(category.products.all())
        if products:
            categories_with_products.append(
                {
                    "name": category.name,
                    "slug": category.slug,
                    "description": category.description,
                    "products": products,
                }
            )
    return categories_with_products or DEFAULT_CATEGORIES


def _get_contacts():
    contacts = list(TeamContact.objects.filter(is_active=True))
    return contacts or DEFAULT_CONTACTS


def _is_owner(user):
    return user.is_authenticated and user.is_staff


def customer_login(request):
    """Customer email/password login. Login ke bina website pages open nahi honge."""

    if request.user.is_authenticated:
        return redirect(request.GET.get("next") or "website:home")

    if request.method == "POST":
        form = CustomerEmailLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"].strip().lower()
            password = form.cleaned_data["password"]
            user = User.objects.filter(username=email).first() or User.objects.filter(email=email).first()

            if user:
                authenticated_user = authenticate(
                    request,
                    username=user.username,
                    password=password,
                )
                if authenticated_user:
                    login(request, authenticated_user)
                    return redirect(request.POST.get("next") or "website:home")

            messages.error(request, "Email ya password sahi nahi hai.")
    else:
        form = CustomerEmailLoginForm()

    return render(
        request,
        "website/customer_login.html",
        {"form": form, "next": request.GET.get("next", "")},
    )


def customer_register(request):
    """Customer signup. Email ko username ke roop me use karte hain."""

    if request.user.is_authenticated:
        return redirect("website:home")

    if request.method == "POST":
        form = CustomerRegisterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            user = User.objects.create_user(
                username=email,
                email=email,
                password=form.cleaned_data["password"],
                first_name=form.cleaned_data["full_name"],
            )
            login(request, user)
            messages.success(request, "Account created. Welcome to the website.")
            return redirect(request.POST.get("next") or "website:home")
    else:
        form = CustomerRegisterForm()

    return render(
        request,
        "website/customer_register.html",
        {"form": form, "next": request.GET.get("next", "")},
    )


def customer_logout(request):
    """Customer logout."""

    logout(request)
    return redirect("website:customer_login")


def owner_login(request):
    """Owner/admin login. Sirf staff/superuser owner dashboard me ja sakte hain."""

    if request.user.is_authenticated and request.user.is_staff:
        return redirect("website:owner_dashboard")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_staff:
                login(request, user)
                return redirect(request.POST.get("next") or "website:owner_dashboard")
            messages.error(request, "Ye account owner/admin account nahi hai.")
        else:
            messages.error(request, "Username ya password sahi nahi hai.")
    else:
        form = AuthenticationForm()

    return render(
        request,
        "website/login.html",
        {"form": form, "next": request.GET.get("next", "")},
    )


def owner_logout(request):
    """Owner logout."""

    logout(request)
    return redirect("website:owner_login")


@login_required(login_url="website:customer_login")
def home(request):
    """Home page: website content dikhata hai aur contact form save karta hai."""

    if request.method == "POST":
        form = ContactLeadForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you. We will contact you soon.")
            return redirect("/#contact")
        messages.error(request, "Please check the form details and try again.")
    else:
        form = ContactLeadForm(initial={"service_needed": request.GET.get("work", "")})

    context = {
        "services": _get_services(),
        "categories": _get_categories(),
        "contacts": _get_contacts(),
        "contact_form": form,
    }
    return render(request, "website/home.html", context)


@login_required(login_url="website:customer_login")
def product_list(request):
    """Product listing page: owner ke database products ko category ke hisaab se dikhata hai."""

    selected_category = request.GET.get("category", "")
    categories = ProductCategory.objects.filter(is_active=True)
    products = Product.objects.select_related("category").filter(is_active=True)

    if selected_category:
        products = products.filter(category__slug=selected_category)

    context = {
        "categories": categories,
        "products": products,
        "selected_category": selected_category,
    }
    return render(request, "website/product_list.html", context)


@login_required(login_url="website:customer_login")
def product_detail(request, product_id):
    """Single product detail page: product info, category, material, use area, and enquiry action."""

    product = get_object_or_404(
        Product.objects.select_related("category"),
        id=product_id,
        is_active=True,
    )
    related_products = (
        Product.objects.filter(category=product.category, is_active=True)
        .exclude(id=product.id)
        .select_related("category")[:4]
    )

    context = {
        "product": product,
        "related_products": related_products,
    }
    return render(request, "website/product_detail.html", context)


@user_passes_test(_is_owner, login_url="website:owner_login")
def owner_dashboard(request):
    """Owner ke liye simple dashboard. Detailed editing Django admin me hoti hai."""

    context = {
        "lead_count": ContactLead.objects.count(),
        "unread_leads": ContactLead.objects.filter(is_read=False).count(),
        "service_count": Service.objects.count(),
        "product_count": Product.objects.count(),
        "latest_leads": ContactLead.objects.all()[:8],
    }
    return render(request, "website/owner_dashboard.html", context)
