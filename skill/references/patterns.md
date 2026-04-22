# Educational Animation Patterns

Battle-tested patterns for ManimCE. Each has a skeleton you can adapt. Combine freely.

## 1. Equation Rearrangement (use `TransformMatchingTex` with `{{ }}`)

**The single highest-leverage pattern for math explainers.** Pre-isolate tokens that should match between steps using `{{ ... }}`. Shared tokens slide into place; new tokens fade in; removed ones fade out.

```python
class EquationSteps(Scene):
    def construct(self):
        steps = [
            MathTex("{{(a + b)}}^2"),
            MathTex("{{(a + b)}}{{(a + b)}}"),
            MathTex("{{a}}^2", "+", "{{a}}{{b}}", "+", "{{b}}{{a}}", "+", "{{b}}^2"),
            MathTex("{{a}}^2", "+", "2{{a}}{{b}}", "+", "{{b}}^2"),
        ]

        self.play(Write(steps[0]))
        self.wait()

        for i in range(len(steps) - 1):
            self.play(TransformMatchingTex(steps[i], steps[i + 1]))
            self.wait()

        box = SurroundingRectangle(steps[-1], color=YELLOW)
        self.play(Create(box))
        self.wait()
```

If two steps don't share substrings at all, fall back to `ReplacementTransform` or `FadeTransform`. Post-0.20, the `{{` must have leading whitespace before it (or be at string start) to be recognized as a group opener.

## 2. Geometric Diagram with Labels

Build a labeled figure piece by piece. Use `Brace` for dimensioning and `next_to` for label placement.

```python
class GeometricDiagram(Scene):
    def construct(self):
        triangle = Polygon(
            ORIGIN, RIGHT * 4, RIGHT * 4 + UP * 3,
            color=BLUE, fill_opacity=0.3
        )

        a_label = MathTex("a").next_to(triangle, DOWN)
        b_label = MathTex("b").next_to(triangle, RIGHT)
        c_label = MathTex("c").move_to(triangle.get_center() + UL * 0.5)

        right_angle = RightAngle(
            Line(ORIGIN, RIGHT * 4),
            Line(RIGHT * 4, RIGHT * 4 + UP * 3),
            length=0.3
        )

        self.play(Create(triangle))
        self.play(
            Write(a_label), Write(b_label), Write(c_label),
            Create(right_angle)
        )
        self.wait()

        brace = Brace(triangle, DOWN)
        brace_label = brace.get_tex("a")
        self.play(Create(brace), Write(brace_label))
        self.wait()
```

## 3. Function Plot with Tracing Dot

Standard pattern for "a value slides through a function and something responds." Use `ValueTracker` + `add_updater`.

```python
class FunctionTrace(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-1, 5, 1], y_range=[-1, 10, 2],
            x_length=8, y_length=5,
            axis_config={"include_numbers": True}
        )
        labels = axes.get_axis_labels(x_label="x", y_label="y")
        graph = axes.plot(lambda x: x**2, color=BLUE, x_range=[0, 3])
        graph_label = axes.get_graph_label(graph, label=r"x^2")

        self.play(Create(axes), Write(labels))
        self.play(Create(graph), Write(graph_label))

        t = ValueTracker(0)
        dot = Dot(color=RED)
        dot.add_updater(lambda m: m.move_to(axes.c2p(t.get_value(), t.get_value()**2)))

        tangent = always_redraw(lambda: axes.plot(
            lambda x: 2 * t.get_value() * (x - t.get_value()) + t.get_value()**2,
            color=YELLOW, x_range=[t.get_value() - 1, t.get_value() + 1]
        ))

        self.add(dot, tangent)
        self.play(t.animate.set_value(3), run_time=4, rate_func=linear)
        self.wait()
```

Why `add_updater` for the dot but `always_redraw` for the tangent? The dot just *moves* (no structural change) — `add_updater` is cheaper. The tangent *rebuilds* (different x_range, different slope) — `always_redraw` handles that.

## 4. Highlight-and-Step Across an Equation

Focus the viewer on one piece of a formula, then shift focus to another. Use `SurroundingRectangle` + `ReplacementTransform`.

```python
class HighlightStep(Scene):
    def construct(self):
        equation = MathTex(
            "\\frac{d}{dx}", "(", "u", "\\cdot", "v", ")", "=",
            "u'", "\\cdot", "v", "+", "u", "\\cdot", "v'"
        ).scale(1.3)
        self.play(Write(equation))
        self.wait()

        box1 = SurroundingRectangle(equation[2], color=YELLOW)   # u
        box2 = SurroundingRectangle(equation[4], color=YELLOW)   # v
        box3 = SurroundingRectangle(equation[7:10], color=BLUE)  # u' * v
        box4 = SurroundingRectangle(equation[11:14], color=BLUE) # u * v'

        self.play(Create(box1))
        self.wait(0.5)
        self.play(ReplacementTransform(box1, box2))
        self.wait(0.5)
        self.play(ReplacementTransform(box2, box3))
        self.wait(0.5)
        self.play(ReplacementTransform(box3, box4))
        self.wait()
```

## 5. Side-by-Side Comparison

Two concepts next to each other. Use `VGroup` + `arrange` + `to_edge`.

```python
class Comparison(Scene):
    def construct(self):
        left_title = Text("Before", color=RED).scale(0.8)
        left_content = Circle(radius=1, color=RED, fill_opacity=0.3)
        left_group = VGroup(left_title, left_content).arrange(DOWN, buff=0.5)
        left_group.to_edge(LEFT, buff=1.5)

        right_title = Text("After", color=GREEN).scale(0.8)
        right_content = Square(side_length=2, color=GREEN, fill_opacity=0.3)
        right_group = VGroup(right_title, right_content).arrange(DOWN, buff=0.5)
        right_group.to_edge(RIGHT, buff=1.5)

        divider = DashedLine(UP * 3, DOWN * 3, color=GREY)

        self.play(FadeIn(left_group, shift=LEFT), FadeIn(divider))
        self.play(FadeIn(right_group, shift=RIGHT))

        arrow = Arrow(left_content.get_right(), right_content.get_left(), buff=0.3)
        self.play(Create(arrow))
        self.wait()
```

## 6. Progressive Build-Up (one idea per beat)

Add elements layer by layer with `LaggedStart` or individual `self.play` calls. This is how 3b1b-style scenes pace: one idea per beat, short wait between.

```python
class BuildUp(Scene):
    def construct(self):
        title = Text("Key Concepts", font_size=40).to_edge(UP)
        self.play(Write(title))

        items = VGroup(*[
            Text(f"Concept {i+1}", font_size=30) for i in range(4)
        ]).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(title, DOWN, buff=0.8)

        self.play(LaggedStart(
            *[FadeIn(item, shift=RIGHT * 0.5) for item in items],
            lag_ratio=0.2,
            run_time=3
        ))
        self.wait()

        self.play(items[1].animate.set_color(YELLOW).scale(1.1))
        self.wait()
```

## 7. Backgrounding Previous Content

When new content enters, fade the old to the edge and reduce opacity. Keeps context visible without competing.

```python
class Backgrounding(Scene):
    def construct(self):
        intro = MathTex(r"x^2 + y^2 = r^2").scale(1.5)
        self.play(Write(intro))
        self.wait()

        # Push it to the top, dim it
        self.play(intro.animate.to_edge(UP).scale(0.6).set_opacity(0.4))

        # Now bring in new content
        circle = Circle(radius=2, color=BLUE, fill_opacity=0.3)
        self.play(Create(circle))
        self.wait()
```

## 8. Data Visualization with BarChart

```python
class DataViz(Scene):
    def construct(self):
        chart = BarChart(
            values=[2, 5, 3, 7, 4],
            bar_names=["Mon", "Tue", "Wed", "Thu", "Fri"],
            y_range=[0, 10, 2],
            y_length=5, x_length=8,
            bar_colors=[BLUE, TEAL, GREEN, YELLOW, RED],
        )

        self.play(Create(chart))
        self.wait()

        self.play(chart.animate.change_bar_values([5, 3, 8, 2, 6]))
        self.wait()
```

## 9. Title Card → Content Transition

Open with a title, fade it out, then begin.

```python
class WithTitleCard(Scene):
    def construct(self):
        title = Text("The Pythagorean Theorem", font_size=48)
        subtitle = Text("A Visual Proof", font_size=28, color=GREY)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.3)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP * 0.3))
        self.wait(1.5)
        self.play(FadeOut(title_group, shift=UP))

        self.next_section("Main Content")
        # ... rest of scene
```

## 10. Zoom-in Focus with `MovingCameraScene`

For "zoom in to show the detail, then zoom back out." Plain `Scene` can't do this — inherit from `MovingCameraScene`.

```python
class ZoomFocus(MovingCameraScene):
    def construct(self):
        self.camera.frame.save_state()

        axes = Axes(x_range=[-5, 5], y_range=[-3, 3])
        graph = axes.plot(lambda x: np.sin(x), color=BLUE)
        self.add(axes, graph)

        # Zoom into a specific point
        target = axes.c2p(PI / 2, 1)
        self.play(
            self.camera.frame.animate.scale(0.4).move_to(target),
            run_time=2
        )
        self.wait(1)

        self.play(Restore(self.camera.frame), run_time=2)
        self.wait()
```

## 11. Vector Field / Flow (3b1b differential-equations aesthetic)

```python
class FieldFlow(Scene):
    def construct(self):
        func = lambda pos: np.sin(pos[0] / 2) * UR + np.cos(pos[1] / 2) * LEFT

        plane = NumberPlane(
            background_line_style={"stroke_opacity": 0.25, "stroke_color": GREY},
        )

        stream_lines = StreamLines(
            func,
            stroke_width=3,
            colors=[BLUE, TEAL, GREEN, YELLOW],
        )

        self.add(plane, stream_lines)
        stream_lines.start_animation(warm_up=False, flow_speed=1.5)
        self.wait(stream_lines.virtual_time / stream_lines.flow_speed)
        self.wait()
```

## 12. Matrix Transformation on the Plane

For linear-algebra explainers — the Essence-of-Linear-Algebra visual.

```python
class MatrixWarp(Scene):
    def construct(self):
        plane = NumberPlane()
        i_hat = Arrow(ORIGIN, RIGHT, buff=0, color=RED, stroke_width=6)
        j_hat = Arrow(ORIGIN, UP, buff=0, color=GREEN, stroke_width=6)

        self.play(Create(plane), GrowArrow(i_hat), GrowArrow(j_hat))

        matrix = [[2, 1], [1, 2]]
        self.play(
            ApplyMatrix(matrix, plane),
            ApplyMatrix(matrix, i_hat),
            ApplyMatrix(matrix, j_hat),
            run_time=3,
        )
        self.wait()
```

## Pacing Cheat Sheet

- `self.wait(0.3)` — between micro-beats of a tight sequence
- `self.wait(0.5)` — between most quick transitions
- `self.wait(1)` — after introducing a concept, before the next beat
- `self.wait(1.5)` — before a reveal, to build anticipation
- `self.wait(2)` — end-of-scene hold so the final frame registers

`run_time` defaults:
- 0.5s — color change, indicate flash
- 1s — fade, write, draw (the default)
- 2s — equation rearrangement, graph morph
- 3-5s — long `LaggedStart` reveals, ambient camera rotation, `ValueTracker` sweep

## Composition Rules (from 3b1b practice)

- **Every movement carries meaning.** If you can't complete "this motion shows that…" in 8 words, delete the movement.
- **One idea per `self.play`.** Parallel animations only when they're part of the same idea.
- **Wait BEFORE reveals, not just after.** The pause creates landing.
- **3-4 colors max per scene.** Use shade variants (`BLUE_E`, `BLUE_A`) for depth cueing.
- **Start with a concrete instance, not an abstraction.** Open on a specific triangle, not a "Definition: right triangle" card.
- **Backgrounding beats clearing.** Shift old content to the edge at 40% opacity; don't `FadeOut` everything unless you're ending a section.
