from manim import *


class RiemannIntegral(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 5, 1],
            y_range=[0, 8, 2],
            x_length=10,
            y_length=5,
            axis_config={"include_tip": False},
        ).to_edge(DOWN, buff=0.8)
        labels = axes.get_axis_labels(x_label="x", y_label="f(x)")

        func = lambda x: 0.2 * x ** 3 - 1.2 * x ** 2 + 2 * x + 1
        curve = axes.plot(func, x_range=[0.2, 4.5], color=BLUE)
        curve_label = axes.get_graph_label(curve, "f(x)", x_val=4.5, direction=UR)

        title = Tex(r"Approximating $\int_{0.5}^{4} f(x)\, dx$").to_edge(UP)

        self.play(Write(title))
        self.play(Create(axes), Write(labels))
        self.play(Create(curve), Write(curve_label))
        self.wait(0.5)

        rects = axes.get_riemann_rectangles(
            curve, x_range=[0.5, 4], dx=0.5, color=[BLUE, GREEN], fill_opacity=0.6
        )
        self.play(Create(rects), run_time=2)
        self.wait(0.5)

        for dx in [0.25, 0.1, 0.04]:
            finer = axes.get_riemann_rectangles(
                curve, x_range=[0.5, 4], dx=dx, color=[BLUE, GREEN], fill_opacity=0.6
            )
            self.play(Transform(rects, finer), run_time=1.2)

        caption = Tex(r"$dx \to 0$: the sum becomes the integral.")
        caption.next_to(axes, UP, buff=0.2).scale(0.8)
        self.play(FadeOut(title), FadeIn(caption, shift=DOWN))
        self.wait()
