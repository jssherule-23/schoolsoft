from django.contrib.admin import SimpleListFilter

class DistanceRangeFilter(SimpleListFilter):
    title = 'Distance Range'
    parameter_name = 'distance_range'

    def lookups(self, request, model_admin):
        return [
            ('0-1', '0 - 1 km'),
            ('1-2', '1 - 2 km'),
            ('2-3', '2 - 3 km'),
            ('3-5', '3 - 5 km'),
            ('5+', '5+ km'),
        ]

    def queryset(self, request, queryset):
        value = self.value()
        if value == '0-1':
            return queryset.filter(distance__lte=1)
        elif value == '1-2':
            return queryset.filter(distance__gt=1, distance__lte=2)
        elif value == '2-3':
            return queryset.filter(distance__gt=2, distance__lte=3)
        elif value == '3-5':
            return queryset.filter(distance__gt=3, distance__lte=5)
        elif value == '5+':
            return queryset.filter(distance__gt=5)
        return queryset
