from manim import *


class VectorFieldFlow(Scene):
    def construct(self):
        func = lambda pos: np.sin(pos[0] / 2) * UR + np.cos(pos[1] / 2) * LEFT

        plane = NumberPlane(
            background_line_style={"stroke_opacity": 0.25, "stroke_color": GREY},
        )

        stream_lines = StreamLines(
            func,
            stroke_width=3,
            max_anchors_per_line=30,
            colors=[BLUE, TEAL, GREEN, YELLOW],
        )

        title = Tex(r"Vector field $\vec F(x,y) = \sin(x/2)\,\hat{u}_1 + \cos(y/2)\,\hat{u}_2$")
        title.scale(0.7).to_edge(UP)
        title.add_background_rectangle(opacity=0.8, buff=0.08)

        self.add(plane)
        self.play(FadeIn(title))
        self.add(stream_lines)

        stream_lines.start_animation(warm_up=False, flow_speed=1.5)
        self.wait(stream_lines.virtual_time / stream_lines.flow_speed)
        self.wait()
