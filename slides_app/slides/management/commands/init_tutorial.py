from django.core.management.base import BaseCommand
from slides.models import Slide, Concept, Example

class Command(BaseCommand):
    help = 'Initialize the platform with a Tutorial slide, concepts, and examples'

    def handle(self, *args, **kwargs):
        slide, created = Slide.objects.get_or_create(
            title="Tutorial sulla Piattaforma",
            defaults={"description": "Una guida introduttiva per capire come funziona questa piattaforma di apprendimento."}
        )

        if not created:
            self.stdout.write(self.style.WARNING("Il tutorial esiste già."))
            return

        concept1 = Concept.objects.create(
            slide=slide,
            title="1. Come leggere le slide e i concetti",
            body="""
Benvenuto! Questa piattaforma è organizzata in **Slide** (il macro-argomento), **Concetti** (i blocchi di spiegazione) ed **Esempi** pratici.

Puoi navigare tra le slide usando il menu laterale. All'interno di una slide troverai la lista dei concetti.

### Funzionalità principali
- **Testo formattato**: grazie a Markdown possiamo usare *grassetto*, elenchi, e blocchi di codice.
- **Formule Matematiche**: la vera potenza è il supporto a LaTeX!

Prosegui al prossimo concetto per vedere come funzionano le formule.
"""
        )

        concept2 = Concept.objects.create(
            slide=slide,
            title="2. Formule Matematiche in LaTeX",
            body="""
Possiamo scrivere formule complesse usando MathJax.
Ad esempio, la formula della risoluzione di un'equazione di secondo grado $ax^2 + bx + c = 0$ è:

$$
x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}
$$

Oppure l'identità di Eulero:
$$ e^{i\\pi} + 1 = 0 $$

Le formule possono anche essere inserite in linea: l'area del cerchio è $A = \\pi r^2$.
"""
        )

        Example.objects.create(
            concept=concept2,
            title="Equazione semplice",
            body="""
Risolvere l'equazione $x^2 - 5x + 6 = 0$.

1. Troviamo i coefficienti: $a=1, b=-5, c=6$
2. Calcoliamo il discriminante $\\Delta = b^2 - 4ac = 25 - 24 = 1$
3. Calcoliamo le soluzioni:
$$
x = \\frac{5 \\pm \\sqrt{1}}{2}
$$
Quindi le soluzioni sono $x_1 = 3$ e $x_2 = 2$.
"""
        )

        self.stdout.write(self.style.SUCCESS("Tutorial generato con successo!"))
