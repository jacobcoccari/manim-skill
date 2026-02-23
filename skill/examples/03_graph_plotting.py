from manim import *
import numpy as np


class GraphPlotting(Scene):
    def construct(self):
        # Create axes with labels
        axes = Axes(
            x_range=[-1, 5, 1],
            y_range=[-1, 10, 2],
            x_length=7,
            y_length=5,
            axis_config={"include_numbers": True},
        )
        labels = axes.get_axis_labels(x_label="x", y_label="y")

        self.play(Create(axes), Write(labels))
        self.wait()

        # Plot a quadratic function
        graph = axes.plot(lambda x: x**2, color=BLUE, x_range=[0, 3])
        graph_label = axes.get_graph_label(
            graph, label=r"x^2", x_val=2.5, direction=LEFT
        )

        self.play(Create(graph), Write(graph_label))
        self.wait()

        # Tracing dot with ValueTracker
        t = ValueTracker(0)

        dot = always_redraw(
            lambda: Dot(
                axes.c2p(t.get_value(), t.get_value() ** 2),
                color=RED,
                radius=0.1,
            )
        )

        # Coordinate label that follows the dot
        coord_label = always_redraw(
            lambda: MathTex(
                f"({t.get_value():.1f}, {t.get_value()**2:.1f})",
                font_size=28,
            ).next_to(
                axes.c2p(t.get_value(), t.get_value() ** 2),
                UR,
                buff=0.2,
            )
        )

        self.add(dot, coord_label)
        self.play(t.animate.set_value(3), run_time=4, rate_func=linear)
        self.wait()

        # Shaded area under the curve
        area = axes.get_area(
            graph, x_range=[0, 2], color=BLUE, opacity=0.3
        )
        area_label = MathTex(
            r"\int_0^2 x^2\,dx = \frac{8}{3}", font_size=28
        )
        area_label.next_to(area, DOWN, buff=0.3)

        self.play(FadeIn(area), Write(area_label))
        self.wait(2)
