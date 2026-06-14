from django.shortcuts import render
from .models import Student
from academic.models import Division
from django.http import JsonResponse
from schoolsoft.utils import get_school_labels

def some_view(request):
    labels = get_school_labels()
    course_label = labels.label_course if labels else "Class"
    # use course_label in context or logic

'''
def get_divisions(request):
    class_id = request.GET.get('class_id')
    if class_id:
        divisions = Division.objects.filter(class_ref=class_id).values('id', 'name')
        return JsonResponse(list(divisions), safe=False)
    return JsonResponse([], safe=False)


def get_divisions(request):
    class_id = request.GET.get('class_id')
    if not class_id:
        return JsonResponse([], safe=False)

    try:
        # ✅ Use correct foreign key name
        divisions = Division.objects.filter(class_ref_id=class_id)
        data = [{'id': div.pk, 'name': div.name} for div in divisions]
        return JsonResponse(data, safe=False)
    except Exception as e:
        print("❌ Error in get_divisions:", e)
        return JsonResponse({'error': 'Internal Server Error'}, status=500)
'''