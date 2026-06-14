from schoolsoft.models import SchoolSettings

def get_school_labels():
    try:
        return SchoolSettings.objects.first()
    except SchoolSettings.DoesNotExist:
        return None