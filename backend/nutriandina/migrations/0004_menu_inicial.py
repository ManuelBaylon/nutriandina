from django.db import migrations

ITEMS = [
    ('Inicio', 'home', '/'),
    ('Establecimientos', 'building', '/establecimiento'),
    ('Comunidades', 'sitemap', '/comunidad'),
    ('Niños', 'user', '/nino'),
    ('Insignias', 'trophy', '/insignia'),
    ('Premios físicos', 'gift', '/premiofisico'),
    ('Ingredientes', 'apple', '/ingrediente'),
    ('Platos', 'list', '/plato'),
]


def cargar_menu(apps, schema_editor):
    Menu = apps.get_model('nutriandina', 'Menu')
    for orden, (texto, icono, ruta) in enumerate(ITEMS, start=1):
        Menu.objects.update_or_create(
            ruta=ruta,
            defaults={'texto': texto, 'icono': icono, 'orden': orden},
        )


class Migration(migrations.Migration):

    dependencies = [
        ('nutriandina', '0003_menu'),
    ]

    operations = [
        migrations.RunPython(cargar_menu, migrations.RunPython.noop),
    ]