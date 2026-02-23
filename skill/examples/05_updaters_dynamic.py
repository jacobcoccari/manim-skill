from manim import *
import numpy as np


class UpdatersDynamic(Scene):
    def construct(self):
        # --- ValueTracker controlling a dynamic graph ---
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-1.5, 1.5, 0.5],
            x_length=8,
            y_length=4,
            axis_config={"include_numbers": True},
        )
        axes.shift(DOWN * 0.5)
        labels = axes.get_axis_labels(x_label="x", y_label="y")

        self.play(Create(axes), Write(labels))

        # Frequency tracker
        freq = ValueTracker(1)

        # Graph that redraws when freq changes
        graph = always_redraw(
            lambda: axes.plot(
                lambda x: np.sin(freq.get_value() * x),
                color=BLUE,
                x_range=[0, 2 * PI],
            )
        )

        # Label showing current frequency
        freq_label = always_redraw(
            lambda: MathTex(
                rf"f = {freq.get_value():.1f}",
                font_size=36,
            ).to_corner(UR)
        )

        self.add(graph, freq_label)
        self.wait()

        # Animate frequency change
        self.play(freq.animate.set_value(3), run_time=3)
        self.wait()
        self.play(freq.animate.set_value(0.5), run_time=2)
        self.wait()

        # --- DecimalNumber with updater ---
        self.play(FadeOut(VGroup(axes, labels, graph, freq_label)))

        # A square whose width is controlled by a tracker
        width_tracker = ValueTracker(2)

        square = always_redraw(
            lambda: Square(
                side_length=width_tracker.get_value(),
                color=GREEN,
                fill_opacity=0.4,
            )
        )

        # Brace that tracks the square width
        brace = always_redraw(
            lambda: Brace(square, DOWN)
        )

        # Decimal number showing the width
        width_display = DecimalNumber(
            width_tracker.get_value(),
            num_decimal_places=2,
            font_size=30,
        )
        width_display.add_updater(
            lambda m: m.set_value(width_tracker.get_value())
        )
        width_display.add_updater(
            lambda m: m.next_to(brace, DOWN, buff=0.1)
        )

        # Area display
        area_text = always_redraw(
            lambda: MathTex(
                rf"A = {width_tracker.get_value()**2:.2f}",
                font_size=36,
            ).to_edge(UP)
        )

        self.add(square, brace, width_display, area_text)
        self.wait()

        # Animate width changes
        self.play(width_tracker.animate.set_value(4), run_time=2)
        self.wait()
        self.play(width_tracker.animate.set_value(1), run_time=2)
        self.wait()
        self.play(width_tracker.animate.set_value(2.5), run_time=1.5)
        self.wait(2)
