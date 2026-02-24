from manim import *
import numpy as np


class MultiObjectChoreography(Scene):
    def construct(self):
        np.random.seed(42)

        # --- Create a grid of colored dots ---
        rows, cols = 6, 8
        dots = VGroup()
        for r in range(rows):
            for c in range(cols):
                color = BLUE if c < cols // 2 else RED
                dot = Dot(radius=0.12, color=color, fill_opacity=0.9)
                dots.add(dot)

        # Arrange as a grid and show
        dots.arrange_in_grid(rows=rows, cols=cols, buff=0.3)
        dots.move_to(ORIGIN)

        title = Text("Ordered State", font_size=36).to_edge(UP)
        box = SurroundingRectangle(dots, color=WHITE, buff=0.3)

        self.play(Write(title), Create(box), run_time=0.8)
        self.play(
            LaggedStartMap(FadeIn, dots, lag_ratio=0.02),
            run_time=1.5,
        )
        self.wait()

        # --- Shuffle positions: animate all dots to random targets ---
        # Compute random positions inside the bounding box
        x_min = box.get_left()[0] + 0.2
        x_max = box.get_right()[0] - 0.2
        y_min = box.get_bottom()[1] + 0.2
        y_max = box.get_top()[1] - 0.2

        random_positions = [
            np.array([
                np.random.uniform(x_min, x_max),
                np.random.uniform(y_min, y_max),
                0,
            ])
            for _ in dots
        ]

        # Also shuffle the colors
        shuffled_colors = [BLUE, RED] * (len(dots) // 2)
        np.random.shuffle(shuffled_colors)

        new_title = Text("Disordered State", font_size=36).to_edge(UP)

        self.play(
            *[
                dot.animate.move_to(pos).set_color(col)
                for dot, pos, col in zip(dots, random_positions, shuffled_colors)
            ],
            ReplacementTransform(title, new_title),
            run_time=2,
        )
        self.wait()

        # --- Reorder: sort back into columns by color ---
        blue_dots = VGroup(*[d for d in dots if np.allclose(d.get_color().to_rgb(), BLUE.to_rgb())])
        red_dots = VGroup(*[d for d in dots if not np.allclose(d.get_color().to_rgb(), BLUE.to_rgb())])

        sorted_title = Text("Re-sorted by Color", font_size=36).to_edge(UP)

        # Create target positions: two columns
        left_targets = VGroup(*[Dot() for _ in blue_dots])
        left_targets.arrange_in_grid(rows=len(blue_dots) // 3, cols=3, buff=0.3)
        left_targets.move_to(LEFT * 2.5)

        right_targets = VGroup(*[Dot() for _ in red_dots])
        right_targets.arrange_in_grid(rows=len(red_dots) // 3, cols=3, buff=0.3)
        right_targets.move_to(RIGHT * 2.5)

        self.play(
            *[d.animate.move_to(t.get_center()) for d, t in zip(blue_dots, left_targets)],
            *[d.animate.move_to(t.get_center()) for d, t in zip(red_dots, right_targets)],
            ReplacementTransform(new_title, sorted_title),
            run_time=2,
        )
        self.wait()

        # --- Scale individual objects with LaggedStart ---
        pulse = [
            dot.animate.scale(1.5).set_color(YELLOW)
            for dot in dots[:8]
        ]
        self.play(LaggedStart(*pulse, lag_ratio=0.1), run_time=1.5)
        self.play(
            *[dot.animate.scale(1 / 1.5).set_color(BLUE) for dot in dots[:8]],
            run_time=0.5,
        )
        self.wait(2)
