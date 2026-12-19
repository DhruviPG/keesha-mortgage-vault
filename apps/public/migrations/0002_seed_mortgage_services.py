from django.db import migrations


SERVICES = [
    (
        "first-time-buyers",
        "First-time buyers",
        "Information to help you understand the steps involved in buying your first home.",
        1,
    ),
    (
        "remortgages",
        "Remortgages",
        "Explore what to consider when reviewing your current mortgage arrangements.",
        2,
    ),
    (
        "buy-to-let",
        "Buy-to-let",
        "Learn about the considerations involved in exploring buy-to-let mortgage options.",
        3,
    ),
    (
        "protection",
        "Protection",
        "Understand how protection products may relate to your financial circumstances.",
        4,
    ),
]


def create_services(apps, schema_editor):
    Service = apps.get_model("public", "Service")
    manager = Service.objects.using(schema_editor.connection.alias)
    for slug, title, description, display_order in SERVICES:
        manager.get_or_create(
            slug=slug,
            defaults={
                "title": title,
                "description": description,
                "display_order": display_order,
            },
        )


class Migration(migrations.Migration):
    dependencies = [
        ("public", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_services, migrations.RunPython.noop),
    ]
