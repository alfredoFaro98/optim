from django.contrib import admin
from .models import Slide, Concept, Example

@admin.register(Slide)
class SlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)

@admin.register(Concept)
class ConceptAdmin(admin.ModelAdmin):
    list_display = ('title', 'slide', 'created_at')
    list_filter = ('slide',)
    search_fields = ('title', 'body')

@admin.register(Example)
class ExampleAdmin(admin.ModelAdmin):
    list_display = ('title', 'concept', 'created_at')
    list_filter = ('concept__slide', 'concept')
    search_fields = ('title', 'body')
