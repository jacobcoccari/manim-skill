from manim import *


class BasicShapes(Scene):
    def construct(self):
        # Create basic shapes with colors and fill
        circle = Circle(radius=1, color=BLUE, fill_opacity=0.5)
        square = Square(side_length=2, color=RED, fill_opacity=0.5)
        triangle = Triangle(color=GREEN, fill_opacity=0.5)

        # Arrange shapes in a horizontal row
        shapes = VGroup(circle, square, triangle).arrange(RIGHT, buff=1)

        # Animate each shape appearing differently
        self.play(Create(circle))
        self.play(FadeIn(square, shift=UP))
        self.play(DrawBorderThenFill(triangle))
        self.wait()

        # Animate group movement using .animate syntax
        self.play(shapes.animate.shift(UP * 1.5))
        self.wait(0.5)

        # Scale the group down
        self.play(shapes.animate.scale(0.6))
        self.wait(0.5)

        # Add labels below each shape
        labels = VGroup(
            Text("Circle", font_size=24),
            Text("Square", font_size=24),
            Text("Rectangle", font_size=24),
        )
        for label, shape in zip(labels, shapes):
            label.next_to(shape, DOWN, buff=0.3)

        self.play(LaggedStartMap(FadeIn, labels, lag_ratio=0.2))
        self.wait()

        # Transform circle into a larger circle with different color
        big_circle = Circle(radius=2, color=YELLOW, fill_opacity=0.7)
        big_circle.move_to(ORIGIN).shift(DOWN)

        self.play(
            FadeOut(shapes[1:]),  # fade out square and triangle
            FadeOut(labels),
            ReplacementTransform(circle, big_circle),
            run_time=2,
        )
        self.wait()

        # Surrounding rectangle for emphasis
        box = SurroundingRectangle(big_circle, color=WHITE, buff=0.2)
        self.play(Create(box))
        self.wait(2)
