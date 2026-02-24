from manim import *


class AnnotatedDiagram(Scene):
    def construct(self):
        # --- Build a flowchart-style diagram ---
        # Create blocks as labeled rectangles
        def make_block(label, color=BLUE, width=2.5, height=0.8):
            rect = RoundedRectangle(
                corner_radius=0.15, width=width, height=height,
                color=color, fill_opacity=0.2, stroke_width=2,
            )
            text = Text(label, font_size=22)
            text.move_to(rect)
            return VGroup(rect, text)

        input_block = make_block("Input Data", TEAL)
        process_block = make_block("Processing", BLUE)
        decision_block = make_block("Validate?", YELLOW)
        output_block = make_block("Output", GREEN)

        # Arrange vertically
        blocks = VGroup(input_block, process_block, decision_block, output_block)
        blocks.arrange(DOWN, buff=0.8)

        # --- Animate blocks appearing one by one ---
        self.play(FadeIn(input_block, shift=DOWN * 0.3))
        self.wait(0.3)

        # Connect with arrows as each block appears
        arrow1 = Arrow(
            input_block.get_bottom(), process_block.get_top(),
            buff=0.1, color=WHITE, stroke_width=2,
        )
        self.play(FadeIn(process_block, shift=DOWN * 0.3), GrowArrow(arrow1))
        self.wait(0.3)

        arrow2 = Arrow(
            process_block.get_bottom(), decision_block.get_top(),
            buff=0.1, color=WHITE, stroke_width=2,
        )
        self.play(FadeIn(decision_block, shift=DOWN * 0.3), GrowArrow(arrow2))
        self.wait(0.3)

        arrow3 = Arrow(
            decision_block.get_bottom(), output_block.get_top(),
            buff=0.1, color=WHITE, stroke_width=2,
        )
        self.play(FadeIn(output_block, shift=DOWN * 0.3), GrowArrow(arrow3))
        self.wait()

        # --- Add a feedback loop with a curved arrow ---
        feedback_arrow = CurvedArrow(
            decision_block.get_right() + RIGHT * 0.1,
            process_block.get_right() + RIGHT * 0.1,
            angle=-TAU / 4,
            color=RED,
            stroke_width=2,
        )
        feedback_label = Text("Retry", font_size=18, color=RED)
        feedback_label.next_to(feedback_arrow, RIGHT, buff=0.15)

        self.play(Create(feedback_arrow), FadeIn(feedback_label))
        self.wait()

        # --- Highlight a block with SurroundingRectangle ---
        highlight = SurroundingRectangle(
            process_block, color=YELLOW, buff=0.15, stroke_width=3,
        )
        self.play(Create(highlight))
        self.wait(0.5)

        # --- Add a Brace with annotation ---
        brace = Brace(
            VGroup(process_block, decision_block), direction=LEFT, color=GREY_B,
        )
        brace_label = Tex(r"Core\\Logic", font_size=22)
        brace_label.next_to(brace, LEFT, buff=0.15)

        self.play(FadeIn(brace), FadeIn(brace_label))
        self.wait()

        # --- Use Indicate and Circumscribe for emphasis ---
        self.play(Indicate(decision_block, color=YELLOW, scale_factor=1.1))
        self.wait(0.3)
        self.play(Circumscribe(output_block, color=GREEN, time_width=2))
        self.wait()

        # --- Add a side annotation with an arrow ---
        note = Text(
            "Logged to DB",
            font_size=18,
            color=GREY_B,
        )
        note.next_to(output_block, RIGHT, buff=1.5)
        note_arrow = Arrow(
            output_block.get_right(),
            note.get_left(),
            buff=0.1,
            color=GREY_B,
            stroke_width=2,
        )

        self.play(GrowArrow(note_arrow), FadeIn(note))
        self.wait(2)
