from django.urls import path
from . import views

app_name = 'slides'

urlpatterns = [
    path('', views.index, name='index'),
    path('slide/<int:slide_id>/', views.slide_detail, name='slide_detail'),
    path('concept/<int:concept_id>/', views.concept_detail, name='concept_detail'),
    path('concept/<int:concept_id>/edit_title/', views.edit_concept_title, name='edit_concept_title'),
    path('slide/<int:slide_id>/edit_title/', views.edit_slide_title, name='edit_slide_title'),
]
