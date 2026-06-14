from schoolsoft.utils import get_school_labels

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        labels = get_school_labels()
        if labels:
            try:
                self.fields['course_details'].label = labels.label_course
            except KeyError:
                pass