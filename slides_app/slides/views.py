from django.shortcuts import render, get_object_or_404, redirect
from .models import Slide, Concept
import markdown

def index(request):
    slides = Slide.objects.all().order_by('created_at')
    first_slide = slides.first()
    context = {
        'slides': slides,
        'current_slide': first_slide,
    }
    return render(request, 'slides/index.html', context)

def slide_detail(request, slide_id):
    slides = Slide.objects.all().order_by('created_at')
    current_slide = get_object_or_404(Slide, id=slide_id)
    context = {
        'slides': slides,
        'current_slide': current_slide,
    }
    return render(request, 'slides/slide_detail.html', context)

def concept_detail(request, concept_id):
    slides = Slide.objects.all().order_by('created_at')
    concept = get_object_or_404(Concept, id=concept_id)
    
    concept.body_html = markdown.markdown(concept.body, extensions=['fenced_code', 'tables'])
    
    examples = concept.examples.all()
    for example in examples:
        example.body_html = markdown.markdown(example.body, extensions=['fenced_code', 'tables'])

    context = {
        'slides': slides,
        'current_slide': concept.slide,
        'concept': concept,
        'examples': examples,
    }
    return render(request, 'slides/concept_detail.html', context)

def edit_concept_title(request, concept_id):
    if request.method == 'POST':
        concept = get_object_or_404(Concept, id=concept_id)
        new_title = request.POST.get('new_title')
        if new_title:
            concept.title = new_title
            concept.save()
        return redirect('slides:concept_detail', concept_id=concept.id)
    return redirect('slides:index')

def edit_slide_title(request, slide_id):
    if request.method == 'POST':
        slide = get_object_or_404(Slide, id=slide_id)
        new_title = request.POST.get('new_title')
        if new_title:
            slide.title = new_title
            slide.save()
        return redirect('slides:slide_detail', slide_id=slide.id)
    return redirect('slides:index')

