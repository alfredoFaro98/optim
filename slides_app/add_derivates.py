from slides.models import Slide, Concept, Example

slide, _ = Slide.objects.get_or_create(
    title="Prerequisito: derivate parziali",
    defaults={"description": "Introduzione alle derivate parziali, gradiente e matrici Hessiane per l'ottimizzazione e il machine learning."}
)

concept, _ = Concept.objects.get_or_create(
    slide=slide,
    title="Definizione di Derivata Parziale",
    defaults={
        "body": """### Definizione
Data $f : \mathbb{R}^n \\to \mathbb{R}$, la **derivata parziale** di $f$ rispetto a $x_i$ è:

$$
\\frac{\\partial f}{\\partial x_i}(x) = \\lim_{h \\to 0} \\frac{f(x_1, \\dots, x_i + h, \\dots, x_n) - f(x_1, \\dots, x_i, \\dots, x_n)}{h}
$$

**Interpretazione**: è la derivata di $f$ rispetto a **una sola variabile**, tenendo tutte le altre fisse.

### Perché ci interessa?
Le derivate parziali sono i **mattoni** del gradiente e della matrice Hessiana, che useremo per trovare i minimi di $f$.
"""}
)

Example.objects.get_or_create(
    concept=concept,
    title="Calcolo di derivate parziali e calcolo numerico",
    defaults={
        "body": """Consideriamo la funzione:
$$ f(x_1, x_2) = x_1^2 + 3x_1x_2 + x_2^2 $$

Derivata rispetto a $x_1$ (tratto $x_2$ come costante):
$$ \\frac{\\partial f}{\\partial x_1} = 2x_1 + 3x_2 $$

Derivata rispetto a $x_2$ (tratto $x_1$ come costante):
$$ \\frac{\\partial f}{\\partial x_2} = 3x_1 + 2x_2 $$

---

#### Esempio numerico
Calcola le derivate parziali in $x = \\begin{pmatrix} 1 \\\\ 2 \\end{pmatrix}$.

$$ \\left. \\frac{\\partial f}{\\partial x_1} \\right|_{x=\\begin{pmatrix} 1 \\\\ 2 \\end{pmatrix}} = 2(1) + 3(2) = 8 $$

$$ \\left. \\frac{\\partial f}{\\partial x_2} \\right|_{x=\\begin{pmatrix} 1 \\\\ 2 \\end{pmatrix}} = 3(1) + 2(2) = 7 $$

In quel punto, $f$ cresce di 8 unità per unità di $x_1$ e di 7 unità per unità di $x_2$.
"""}
)

print("Contenuto sulle Derivate Parziali inserito con successo!")
