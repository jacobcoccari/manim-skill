from manim import *


class BarChartData(Scene):
    def construct(self):
        title = Text("Quarterly Revenue ($M)", font_size=36).to_edge(UP)

        initial_values = [12, 20, 35, 28, 45]
        chart = BarChart(
            values=initial_values,
            bar_names=["Q1", "Q2", "Q3", "Q4", "Q5"],
            y_range=[0, 60, 10],
            y_length=5,
            x_length=8,
            x_axis_config={"font_size": 32},
            bar_colors=[BLUE, TEAL, GREEN, YELLOW, ORANGE],
        )
        bar_lbls = chart.get_bar_labels(font_size=28)

        self.play(FadeIn(title))
        self.play(Create(chart), run_time=2)
        self.play(FadeIn(bar_lbls))
        self.wait(0.5)

        new_values = [30, 15, 42, 50, 38]
        self.play(
            chart.animate.change_bar_values(new_values),
            run_time=2,
        )

        new_bar_lbls = chart.get_bar_labels(font_size=28)
        self.play(FadeOut(bar_lbls), FadeIn(new_bar_lbls))
        self.wait()
