from django.contrib import admin

from .models import Fan,Savol,Javob,Student

from import_export.admin import ImportExportModelAdmin



@admin.register(Student)
class StudentAdmin(ImportExportModelAdmin):
    ordering = ('id',)
    list_display = ( 'id','FISh', 'seriya','raqami', 'sinf', 'school')
    list_filter = ('sinf',)

admin.site.register(Fan)
class JavobInline(admin.TabularInline):
    model = Javob
    extra = 3  # Har bir savolga 3 ta javob qo'shish imkoniyati

@admin.register(Savol)
class SavolAdmin(admin.ModelAdmin):
    inlines = [JavobInline]
    list_display = ['matn']

@admin.register(Javob)
class JavobAdmin(admin.ModelAdmin):
    list_display = ['matn', 'savol', 'togri']
    list_filter = ['savol', 'togri']