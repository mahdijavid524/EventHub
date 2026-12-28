from django.db import migrations


def make_city_names_persian(apps, schema_editor):
    Event = apps.get_model("events", "Event")
    Event.objects.filter(city="Tehran").update(city="تهران")


class Migration(migrations.Migration):
    dependencies = [
        ("events", "0004_event_venue"),
    ]

    operations = [
        migrations.RunPython(make_city_names_persian, migrations.RunPython.noop),
    ]
