from manim import *


class TransformExamples(Scene):
    def construct(self):
        # --- Transform vs ReplacementTransform ---
        title = Text("Transform Types", font_size=40).to_edge(UP)
        self.play(Write(title))

        circle = Circle(radius=1, color=BLUE, fill_opacity=0.5)
        square = Square(side_length=2, color=RED, fill_opacity=0.5)

        circle.shift(LEFT * 2)
        square.shift(RIGHT * 2)

        self.play(Create(circle))
        self.wait(0.5)

        # ReplacementTransform: source is removed, target is added
        self.play(ReplacementTransform(circle, square))
        self.wait()
        self.play(FadeOut(square))

        # --- TransformMatchingTex for equations ---
        self.play(FadeOut(title))
        eq_title = Text("Equation Morphing", font_size=40).to_edge(UP)
        self.play(Write(eq_title))

        eq1 = MathTex(r"a^2 + b^2 = c^2")
        eq2 = MathTex(r"c^2 = a^2 + b^2")
        eq3 = MathTex(r"c = \sqrt{a^2 + b^2}")

        self.play(Write(eq1))
        self.wait()

        self.play(TransformMatchingTex(eq1, eq2))
        self.wait()

        self.play(TransformMatchingTex(eq2, eq3))
        self.wait()

        # --- MoveToTarget pattern ---
        self.play(FadeOut(eq3), FadeOut(eq_title))
        mt_title = Text("MoveToTarget Pattern", font_size=40).to_edge(UP)
        self.play(Write(mt_title))

        dots = VGroup(*[
            Dot(color=BLUE, radius=0.15) for _ in range(6)
        ]).arrange(RIGHT, buff=0.5)

        self.play(LaggedStartMap(FadeIn, dots, lag_ratio=0.15))
        self.wait()

        # Generate targets: rearrange into a circle
        for i, dot in enumerate(dots):
            dot.generate_target()
            angle = i * TAU / len(dots)
            dot.target.move_to(
                2 * RIGHT * np.cos(angle) + 2 * UP * np.sin(angle)
            )
            dot.target.set_color(
                [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE][i]
            )

        self.play(
            LaggedStartMap(MoveToTarget, dots, lag_ratio=0.1),
            run_time=2,
        )
        self.wait()

        # --- Succession: sequential animations ---
        self.play(
            Succession(
                *[Indicate(dot, color=WHITE, scale_factor=2) for dot in dots],
            ),
            run_time=3,
        )
        self.wait(2)
