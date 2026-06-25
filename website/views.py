from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Prefetch
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ContactLeadForm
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


@login_required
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
