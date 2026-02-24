from manim import *
import numpy as np


class ThreeDSurface(ThreeDScene):
    def construct(self):
        # --- Set up 3D axes and camera ---
        axes = ThreeDAxes(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
            z_range=[-2, 2, 1],
            x_length=6,
            y_length=6,
            z_length=4,
        )
        axis_labels = axes.get_axis_labels(
            x_label="x", y_label="y", z_label="z"
        )

        self.set_camera_orientation(phi=70 * DEGREES, theta=-45 * DEGREES)
        self.play(Create(axes), Write(axis_labels), run_time=1.5)
        self.wait(0.5)

        # --- Title fixed in 2D screen space ---
        title = Text("Saddle Surface", font_size=36, color=YELLOW)
        title.to_corner(UL)
        self.add_fixed_in_frame_mobjects(title)
        self.play(Write(title))

        # --- Create a parametric surface: saddle z = x^2 - y^2 ---
        saddle = Surface(
            lambda u, v: axes.c2p(u, v, u**2 - v**2),
            u_range=[-1.5, 1.5],
            v_range=[-1.5, 1.5],
            resolution=(30, 30),
        )
        saddle.set_style(fill_opacity=0.7, stroke_width=0.5)
        saddle.set_fill_by_value(
            axes=axes,
            colorscale=[(BLUE, -2), (GREEN, 0), (RED, 2)],
        )

        self.play(Create(saddle), run_time=2)
        self.wait()

        # --- Equation label fixed in frame ---
        equation = MathTex(r"z = x^2 - y^2", font_size=32)
        equation.to_corner(UR)
        self.add_fixed_in_frame_mobjects(equation)
        self.play(Write(equation))

        # --- Ambient camera rotation to show 3D depth ---
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(4)
        self.stop_ambient_camera_rotation()

        # --- Transition to a different surface: paraboloid ---
        new_title = Text("Paraboloid", font_size=36, color=TEAL)
        new_title.to_corner(UL)
        new_eq = MathTex(r"z = x^2 + y^2", font_size=32)
        new_eq.to_corner(UR)

        paraboloid = Surface(
            lambda u, v: axes.c2p(u, v, u**2 + v**2),
            u_range=[-1.2, 1.2],
            v_range=[-1.2, 1.2],
            resolution=(30, 30),
        )
        paraboloid.set_style(fill_opacity=0.7, stroke_width=0.5)
        paraboloid.set_fill_by_value(
            axes=axes,
            colorscale=[(PURPLE, 0), (ORANGE, 1.5), (YELLOW, 3)],
        )

        # Swap labels (must add to fixed frame before animating)
        self.add_fixed_in_frame_mobjects(new_title, new_eq)
        self.play(
            ReplacementTransform(saddle, paraboloid),
            ReplacementTransform(title, new_title),
            ReplacementTransform(equation, new_eq),
            run_time=2,
        )

        # --- Manual camera move to a different angle ---
        self.move_camera(phi=50 * DEGREES, theta=-120 * DEGREES, run_time=2)
        self.wait()

        # --- Add a 3D point on the surface ---
        point = Dot3D(
            point=axes.c2p(0.8, 0.5, 0.8**2 + 0.5**2),
            color=WHITE,
            radius=0.08,
        )
        self.play(FadeIn(point, scale=2))
        self.wait(2)
