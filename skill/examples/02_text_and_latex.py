from manim import *


class TextAndLatex(Scene):
    def construct(self):
        # Plain text with styling
        title = Text("The Quadratic Formula", font_size=48, color=YELLOW)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait()

        # LaTeX equation
        formula = MathTex(
            r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
            font_size=60,
        )
        self.play(Write(formula))
        self.wait()

        # Multi-part MathTex for selective coloring
        formula_colored = MathTex(
            r"x", "=", r"\frac{-b \pm \sqrt{b^2 - 4ac}}{2a}",
            font_size=60,
        )
        formula_colored.move_to(formula)
        formula_colored[0].set_color(RED)

        self.play(TransformMatchingTex(formula, formula_colored))
        self.wait()

        # Mixed text and math using Tex
        explanation = Tex(
            r"where $a$, $b$, and $c$ are coefficients",
            font_size=32,
        )
        explanation.next_to(formula_colored, DOWN, buff=0.8)
        self.play(FadeIn(explanation, shift=UP * 0.3))
        self.wait()

        # Equation steps — build derivation
        self.play(FadeOut(VGroup(title, formula_colored, explanation)))
        self.wait(0.5)

        step_title = Text("Derivation", font_size=40).to_edge(UP)
        self.play(Write(step_title))

        step1 = MathTex(r"ax^2 + bx + c = 0")
        step2 = MathTex(r"x^2 + \frac{b}{a}x = -\frac{c}{a}")
        step3 = MathTex(
            r"x^2 + \frac{b}{a}x + \frac{b^2}{4a^2}"
            r"= \frac{b^2}{4a^2} - \frac{c}{a}"
        )

        steps = VGroup(step1, step2, step3).arrange(DOWN, buff=0.6)
        steps.next_to(step_title, DOWN, buff=0.8)

        self.play(Write(step1))
        self.wait()
        self.play(Write(step2))
        self.wait()
        self.play(Write(step3))
        self.wait(2)
