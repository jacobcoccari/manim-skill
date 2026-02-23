from manim import *


class TextAndLatex(Scene):
    def construct(self):
        # Plain text with styling
        title = Text("The Quadratic Formula", font_size=48, color=YELLOW)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait()

        # LaTeX equation — use single string for complex nested braces
        formula = MathTex(
            r"x = {-b \pm \sqrt{b^2 - 4ac} \over 2a}",
            font_size=60,
        )
        self.play(Write(formula))
        self.wait()

        # Indicate parts of the formula
        self.play(Indicate(formula, color=RED, scale_factor=1.1))
        self.wait()

        # Mixed text and math using Tex
        explanation = Tex(
            r"where $a$, $b$, and $c$ are coefficients",
            font_size=32,
        )
        explanation.next_to(formula, DOWN, buff=0.8)
        self.play(FadeIn(explanation, shift=UP * 0.3))
        self.wait()

        # Equation steps — build derivation
        self.play(FadeOut(VGroup(title, formula, explanation)))
        self.wait(0.5)

        step_title = Text("Derivation", font_size=40).to_edge(UP)
        self.play(Write(step_title))

        step1 = MathTex(r"ax^2 + bx + c = 0")
        step2 = MathTex(r"x^2 + {b \over a}x = -{c \over a}")
        step3 = MathTex(
            r"x^2 + {b \over a}x + {b^2 \over 4a^2}"
            r"= {b^2 \over 4a^2} - {c \over a}"
        )

        steps = VGroup(step1, step2, step3).arrange(DOWN, buff=0.6)
        steps.next_to(step_title, DOWN, buff=0.8)

        self.play(Write(step1))
        self.wait()
        self.play(Write(step2))
        self.wait()
        self.play(Write(step3))
        self.wait(2)
