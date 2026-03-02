from django.db import models

class Slide(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Concept(models.Model):
    slide = models.ForeignKey(Slide, on_delete=models.CASCADE, related_name='concepts')
    title = models.CharField(max_length=200)
    body = models.TextField(help_text="Markdown content with LaTeX support. Formulas can be wrapped in $$...$$ or \\(...\\).")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.slide.title} - {self.title}"

class Example(models.Model):
    concept = models.ForeignKey(Concept, on_delete=models.CASCADE, related_name='examples')
    title = models.CharField(max_length=200)
    body = models.TextField(help_text="Markdown content with LaTeX support.")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
