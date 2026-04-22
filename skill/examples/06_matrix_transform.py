from manim import *


class MatrixTransformPlane(Scene):
    def construct(self):
        plane = NumberPlane(
            x_range=[-7, 7, 1],
            y_range=[-4, 4, 1],
            background_line_style={"stroke_color": BLUE_D, "stroke_opacity": 0.6},
        )

        i_hat = Arrow(plane.c2p(0, 0), plane.c2p(1, 0),
                      buff=0, color=RED, stroke_width=6)
        j_hat = Arrow(plane.c2p(0, 0), plane.c2p(0, 1),
                      buff=0, color=GREEN, stroke_width=6)

        title = Tex(r"Applying $M = \begin{bmatrix}1 & 1 \\ 0 & 2/3\end{bmatrix}$")
        title.to_edge(UP)
        title.add_background_rectangle(opacity=0.8, buff=0.1)

        self.play(Create(plane))
        self.play(GrowArrow(i_hat), GrowArrow(j_hat))
        self.play(FadeIn(title))
        self.wait(0.5)

        matrix = [[1, 1], [0, 2 / 3]]

        self.play(
            ApplyMatrix(matrix, plane),
            ApplyMatrix(matrix, i_hat),
            ApplyMatrix(matrix, j_hat),
            run_time=3,
        )
        self.wait(0.5)

        caption = Tex(
            r"Grid lines stay lines; $\hat{\imath}$ and $\hat{\jmath}$ land on the matrix's columns."
        ).scale(0.7).to_edge(DOWN)
        caption.add_background_rectangle(opacity=0.8, buff=0.1)
        self.play(FadeIn(caption))
        self.wait()
