from django.contrib.gis.admin import GISModelAdmin
from django.contrib import admin
from django.urls import path
from django.utils.html import format_html
from django import forms
from django.contrib.gis.db import models
from io import BytesIO
from django.shortcuts import redirect
from django.http import HttpResponse

from .views import export_routes_to_pdf
from .models import Bus, PickupDropPoint, PickupDropArea, Location, Route, RouteLocation
from .filters import DistanceRangeFilter

import openpyxl
from openpyxl.utils import get_column_letter
from openpyxl.styles import Font, Alignment, PatternFill
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.dimensions import ColumnDimension
from .forms import BusAdminForm  
from .widgets import IndianNumberInput


# Unregister first

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    form = BusAdminForm
    def formatted_purchase_value(self, obj):
        if obj.purchase_value is None:
            return "-"

        amount = int(obj.purchase_value)
        s = str(amount)

        if len(s) <= 3:
            return f"₹{s}"
        else:
            # Indian format: last 3 digits, then 2-digit groups
            last3 = s[-3:]
            other = s[:-3]
            parts = []
            while len(other) > 2:
                parts.insert(0, other[-2:])
                other = other[:-2]
            if other:
                parts.insert(0, other)
            return f"₹{','.join(parts)},{last3}"

    formatted_purchase_value.short_description = "Purchase Value"
    formatted_purchase_value.admin_order_field = "purchase_value"

    list_display = (
        'name',
        'short_name',
        'reg_number',
        'engine_number',
        'chassis_number',
        'make',
        'model_number',
        'purchase_date',
        'formatted_purchase_value',
        'created'
    )

    search_fields = ('name', 'reg_number')
    list_filter = ('make', 'purchase_date')
    ordering = ('-created',)
    
class RouteLocationInline(admin.TabularInline):
    model = RouteLocation
    extra = 1
    autocomplete_fields = ['location']
    formfield_overrides = {
        models.ForeignKey: {
            'widget': forms.Select(attrs={'style': 'min-width: 300px;'})
        }
    }

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('route_number', 'area', 'short_name', 'bus', 'created')
    search_fields = ['route_number', 'short_name', 'area'] 
    inlines = [RouteLocationInline]
    formfield_overrides = {
        models.ForeignKey: {'widget': forms.Select(attrs={'style': 'min-width: 300px;'})}
    }
    actions = ['export_routes_to_excel', 'export_routes_to_pdf']

    @admin.action(description="Export routes to Excel")
    def export_routes_to_excel(self, request, queryset):
        wb = Workbook()
        ws = wb.active
        ws.title = "Routes"

        # Heading row
        ws.merge_cells('A1:D1')
        heading_cell = ws['A1']
        heading_cell.value = "List of School Van Routes"
        heading_cell.font = Font(size=14, bold=True, name='Calibri')
        heading_cell.alignment = Alignment(horizontal='center', vertical='center')

        # Header row (start from row 2)
        headers = ['Route', 'Route Area', 'Via Route', 'Locations']
        header_fill = PatternFill(start_color="C0C0C0", end_color="C0C0C0", fill_type="solid")
        header_font = Font(bold=True, name='Calibri')
        header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

        ws.append(headers)

        for col_num, col_title in enumerate(headers, 1):
            cell = ws.cell(row=2, column=col_num)
            cell.value = col_title
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = header_alignment
            ws.column_dimensions[get_column_letter(col_num)].width = 25

        queryset = queryset.prefetch_related('locations__location')

        for route in queryset:
            location_names = ', '.join(rl.location.name for rl in route.locations.all())
            row = [
                route.route_number,
                str(route.area) if route.area else '',
                route.short_name,
                location_names
            ]
            ws.append(row)

        # Align cells in data rows
        for row in ws.iter_rows(min_row=3, max_row=ws.max_row):
            for cell in row:
                cell.alignment = Alignment(vertical="center", wrap_text=True)
            row[0].alignment = Alignment(horizontal="center", vertical="center")

        # Adjust row height
        for row in ws.iter_rows(min_row=1, max_row=ws.max_row):
            ws.row_dimensions[row[0].row].height = 24

        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="routes.xlsx"'
        wb.save(response)
        return response
   
    @admin.action(description="Export routes to PDF")
    def export_routes_to_pdf(self, request, queryset):
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="route_locations.pdf"'

        doc = SimpleDocTemplate(response, pagesize=A4)
        elements = []
        styles = getSampleStyleSheet()

        heading_style = ParagraphStyle(
            name="HeadingCentered",
            parent=styles['Heading1'],
            fontName='Helvetica-Bold',
            fontSize=16,
            alignment=TA_CENTER,
            spaceAfter=6
        )

        
        column_heading_style = ParagraphStyle(
                name="HeadingCenter",
                fontName='Times-Bold',
                fontSize=10,
                alignment=TA_CENTER
        )     
        
        body_style = ParagraphStyle(
            name="TableBody",
            fontName='Times-Roman',
            fontSize=9,
            leading= 14
        )

        bold_style = ParagraphStyle(
            name="TableBody",
            fontName='Times-Bold',
            fontSize=11,
            leading= 14,
            alignment=TA_CENTER
        )

        elements.append(Paragraph("List of School Van Routes ", heading_style))
        elements.append(Spacer(1, 6))

        data = [[
                Paragraph('Route', column_heading_style),
                Paragraph('Area', column_heading_style),
                Paragraph('Via Route', column_heading_style),
                Paragraph('Locations', column_heading_style)
                ]]
        
        queryset = queryset.prefetch_related('locations__location').order_by('route_number')

        for route in queryset:
            location_names = ', '.join(rl.location.name for rl in route.locations.all())
            location_para = Paragraph(location_names, body_style)
            data.append([
            Paragraph(str(route.route_number), bold_style), 
            Paragraph(str(route.area) if route.area else '', body_style),
            Paragraph(route.short_name, body_style), 
            location_para
        ])
        
        table = Table(data, colWidths=[40, 120, 120, 250])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0),10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))

        elements.append(table)
        doc.build(elements)
        return response


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_name', 'created')
    search_fields = ['name', 'short_name']

    def has_view_permission(self, request, obj=None):
        return request.user.is_authenticated

    def has_module_permission(self, request):
        return request.user.is_authenticated

    def has_change_permission(self, request, obj=None):
        return request.user.is_authenticated


@admin.register(PickupDropPoint)
class PickupDropPointAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'short_name', 'colored_category', 'get_location_name', 'sublocation',
        'formatted_landmark', 'distance', 'farebase', 'narrations',
        'latitude', 'longitude', 'created', 'updated',
    )
    exclude = ('sridpoint', 'updated')
    search_fields = ('name', 'short_name')
    list_filter = ('category', DistanceRangeFilter)
    ordering = ('distance', 'created')

    def get_location_name(self, obj):
        return obj.location.name if obj.location else '–'
    get_location_name.short_description = 'Location Name'

    def changelist_view(self, request, extra_context=None):
        response = super().changelist_view(request, extra_context)
        try:
            queryset = response.context_data['cl'].queryset
            total = queryset.count()
            response.context_data['title'] += f" (Total: {total})"
        except:
            pass
        return response

    def formatted_landmark(self, obj):
        return obj.landmark if obj.landmark else '–'
    formatted_landmark.short_description = 'Landmark'

    def colored_category(self, obj):
        color_map = {
            'Normal': '#28a745',
            'Difficult': '#ffc107',
            'Very Difficult': '#dc3545',
        }
        color = color_map.get(obj.category, '#6c757d')
        return format_html(
            '<span style="padding: 3px 8px; background-color: {}; color: white; border-radius: 8px;">{}</span>',
            color,
            obj.category
        )
    colored_category.short_description = 'Category'


@admin.register(PickupDropArea)
class PickupDropAreaAdmin(admin.ModelAdmin):
    list_display = ('name', 'short_name', 'created')



    