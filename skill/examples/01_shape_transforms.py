from manim import *


class ShapeTransforms(Scene):
    def construct(self):
        circle = Circle(radius=1, color=BLUE, fill_opacity=0.5)
        square = Square(side_length=2, color=RED, fill_opacity=0.5)
        triangle = Triangle(color=GREEN, fill_opacity=0.5).scale(1.2)

        shapes = VGroup(circle, square, triangle).arrange(RIGHT, buff=1)

        self.play(
            Create(circle),
            DrawBorderThenFill(square),
            SpiralIn(triangle),
            run_time=2,
        )
        self.wait(0.5)

        self.play(shapes.animate.shift(UP * 0.5))
        self.play(square.animate.set_fill(ORANGE).rotate(PI / 4))
        self.play(triangle.animate.scale(0.5).shift(DOWN))
        self.wait(0.5)

        pentagon = RegularPolygon(n=5, color=PURPLE, fill_opacity=0.6).scale(1.2)
        pentagon.move_to(square)
        self.play(ReplacementTransform(square, pentagon), run_time=1.5)
        self.wait(0.5)

        self.play(FadeOut(circle), FadeOut(pentagon), FadeOut(triangle))
        self.wait()
