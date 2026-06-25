from django.db import migrations


def seed_initial_data(apps, schema_editor):
    Service = apps.get_model("website", "Service")
    ProductCategory = apps.get_model("website", "ProductCategory")
    Product = apps.get_model("website", "Product")
    TeamContact = apps.get_model("website", "TeamContact")

    services = [
        ("FW", "Custom Furniture", "Bed, sofa, chair, dining table, wardrobe, cabinet, counter, and full custom furniture work."),
        ("AW", "Aluminium Windows", "Sliding windows, fixed windows, glass fitting, grill support, and premium frame finishing."),
        ("AD", "Aluminium Doors", "Home, shop, office, balcony, bathroom, and partition area aluminium doors."),
        ("GP", "Glass Partitions", "Office cabin, showroom, shop front, and home interior glass partition work."),
        ("KW", "Kitchen Work", "Modular kitchen cabinets, storage, shelves, shutters, and aluminium kitchen fittings."),
        ("RS", "Repair Service", "Repair, replacement, fitting, alignment, polishing, hardware, and maintenance work."),
    ]
    for index, (icon, title, description) in enumerate(services, start=1):
        Service.objects.get_or_create(
            title=title,
            defaults={
                "icon": icon,
                "description": description,
                "sort_order": index,
                "is_active": True,
            },
        )

    contacts = [
        ("Rajesh Rai", "Owner / Work Consultation", "9794491007"),
        ("Vikas Rai", "Aluminium Work", "8737878916"),
        ("Rakesh Rai", "Site Visit / Support", "+91 95989 09275"),
    ]
    for index, (name, role, phone) in enumerate(contacts, start=1):
        TeamContact.objects.get_or_create(
            phone=phone,
            defaults={
                "name": name,
                "role": role,
                "sort_order": index,
                "is_active": True,
            },
        )

    category_data = [
        (
            "Furniture Items",
            "furniture-items",
            "Wood and board furniture for home, shop, office, and custom interior needs.",
            [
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
        ),
        (
            "Aluminium Work",
            "aluminium-work",
            "Aluminium and glass work with strong frame, clean fitting, and long life.",
            [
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
        ),
        (
            "Custom Projects",
            "custom-projects",
            "Mixed furniture and aluminium project work for complete home/shop finishing.",
            [
                "Home Interior",
                "Shop Furniture",
                "Office Setup",
                "Showroom Display",
                "Kitchen Setup",
                "Repair And Maintenance",
            ],
        ),
    ]

    for category_index, (name, slug, description, products) in enumerate(category_data, start=1):
        category, _created = ProductCategory.objects.get_or_create(
            slug=slug,
            defaults={
                "name": name,
                "description": description,
                "sort_order": category_index,
                "is_active": True,
            },
        )
        for product_index, product_name in enumerate(products, start=1):
            Product.objects.get_or_create(
                category=category,
                name=product_name,
                defaults={
                    "description": f"Custom {product_name.lower()} work with proper measurement and finishing.",
                    "material": "Wood / board / aluminium as required",
                    "use_area": "Home, shop, office, and custom site",
                    "is_featured": product_index <= 4,
                    "is_active": True,
                    "sort_order": product_index,
                },
            )


def reverse_seed_initial_data(apps, schema_editor):
    pass


class Migration(migrations.Migration):
    dependencies = [
        ("website", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_initial_data, reverse_seed_initial_data),
    ]
