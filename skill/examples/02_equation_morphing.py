from manim import *


class EquationMorphing(Scene):
    def construct(self):
        title = Tex(r"Rearranging the Pythagorean theorem").scale(0.9)
        title.to_edge(UP)
        self.play(Write(title))

        eq1 = MathTex("{{a}}^2", "+", "{{b}}^2", "=", "{{c}}^2").scale(1.8)
        eq2 = MathTex("{{a}}^2", "=", "{{c}}^2", "-", "{{b}}^2").scale(1.8)
        eq3 = MathTex("{{a}}", "=", r"\sqrt{", "{{c}}^2", "-", "{{b}}^2", "}").scale(1.8)

        self.play(Write(eq1))
        self.wait(0.5)

        self.play(TransformMatchingTex(eq1, eq2))
        self.wait(0.5)

        self.play(TransformMatchingTex(eq2, eq3))
        self.wait(0.5)

        box = SurroundingRectangle(eq3, color=YELLOW, buff=0.2)
        self.play(Create(box))
        self.wait()
