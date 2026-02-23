# Educational Animation Patterns

Common patterns for creating educational Manim animations. Each pattern includes a skeleton with the key structure — adapt and combine them for complex scenes.

## 1. Step-by-Step Equation Derivation

Show an equation transforming through algebraic steps. Use `TransformMatchingTex` to smoothly morph matching LaTeX substrings between steps.

```python
class EquationSteps(Scene):
    def construct(self):
        steps = [
            MathTex(r"(a + b)^2"),
            MathTex(r"(a + b)(a + b)"),
            MathTex(r"a^2 + ab + ba + b^2"),
            MathTex(r"a^2 + 2ab + b^2"),
        ]

        self.play(Write(steps[0]))
        self.wait()

        for i in range(len(steps) - 1):
            self.play(TransformMatchingTex(steps[i], steps[i + 1]))
            self.wait()

        # Highlight final result
        box = SurroundingRectangle(steps[-1], color=YELLOW)
        self.play(Create(box))
        self.wait()
```

For equation steps that don't share substrings, use `ReplacementTransform` or `FadeTransform` instead.

## 2. Geometric Proof / Diagram

Build a labeled geometric diagram with annotations. Use `Brace` and `MathTex` labels positioned with `next_to`.

```python
class GeometricDiagram(Scene):
    def construct(self):
        # Create the shape
        triangle = Polygon(
            ORIGIN, RIGHT * 4, RIGHT * 4 + UP * 3,
            color=BLUE, fill_opacity=0.3
        )

        # Label sides
        a_label = MathTex("a").next_to(triangle, DOWN)
        b_label = MathTex("b").next_to(triangle, RIGHT)
        c_label = MathTex("c").move_to(
            triangle.get_center() + UL * 0.5
        )

        # Right angle marker
        right_angle = RightAngle(
            Line(ORIGIN, RIGHT * 4),
            Line(RIGHT * 4, RIGHT * 4 + UP * 3),
            length=0.3
        )

        # Build up piece by piece
        self.play(Create(triangle))
        self.play(
            Write(a_label), Write(b_label), Write(c_label),
            Create(right_angle)
        )
        self.wait()

        # Add annotation
        brace = Brace(triangle, DOWN)
        brace_label = brace.get_tex("\\text{base} = a")
        self.play(Create(brace), Write(brace_label))
        self.wait()
```

## 3. Function Plot with Tracing Dot

Plot a function and animate a dot moving along it using `ValueTracker` and `always_redraw`.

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

        # Tracing dot with value tracker
        t = ValueTracker(0)
        dot = always_redraw(
            lambda: Dot(axes.c2p(t.get_value(), t.get_value()**2), color=RED)
        )
        # Optional: tangent line at current point
        tangent = always_redraw(lambda: axes.plot(
            lambda x: 2 * t.get_value() * (x - t.get_value()) + t.get_value()**2,
            color=YELLOW, x_range=[t.get_value() - 1, t.get_value() + 1]
        ))

        self.add(dot, tangent)
        self.play(t.animate.set_value(3), run_time=4, rate_func=linear)
        self.wait()
```

## 4. Side-by-Side Comparison

Show two concepts next to each other with titles. Use `VGroup` and `to_edge` for layout.

```python
class Comparison(Scene):
    def construct(self):
        # Left side
        left_title = Text("Before", color=RED).scale(0.8)
        left_content = Circle(radius=1, color=RED, fill_opacity=0.3)
        left_group = VGroup(left_title, left_content).arrange(DOWN, buff=0.5)
        left_group.to_edge(LEFT, buff=1.5)

        # Right side
        right_title = Text("After", color=GREEN).scale(0.8)
        right_content = Square(side_length=2, color=GREEN, fill_opacity=0.3)
        right_group = VGroup(right_title, right_content).arrange(DOWN, buff=0.5)
        right_group.to_edge(RIGHT, buff=1.5)

        # Divider
        divider = DashedLine(UP * 3, DOWN * 3, color=GRAY)

        # Animate
        self.play(FadeIn(left_group, shift=LEFT), FadeIn(divider))
        self.play(FadeIn(right_group, shift=RIGHT))

        # Arrow between them
        arrow = Arrow(left_content.get_right(), right_content.get_left(), buff=0.3)
        self.play(Create(arrow))
        self.wait()
```

## 5. Highlight and Annotate

Draw attention to parts of a diagram or equation using indication animations and arrows.

```python
class HighlightPattern(Scene):
    def construct(self):
        equation = MathTex(r"F", "=", "m", r"\cdot", "a")
        equation.scale(2)
        self.play(Write(equation))
        self.wait()

        # Highlight a part
        self.play(Indicate(equation[0], color=YELLOW))

        # Surround with rectangle
        force_box = SurroundingRectangle(equation[0], color=YELLOW, buff=0.15)
        force_label = Text("Force", font_size=24, color=YELLOW)
        force_label.next_to(force_box, UP)
        self.play(Create(force_box), Write(force_label))
        self.wait()

        # Circumscribe another part
        self.play(Circumscribe(equation[2:], color=RED))

        # Arrow annotation
        note = Text("mass times\nacceleration", font_size=24).shift(DOWN * 2)
        arrow = Arrow(note.get_top(), equation[2:].get_bottom(), buff=0.2)
        self.play(Write(note), Create(arrow))
        self.wait()
```

## 6. Progressive Build-Up

Add elements layer by layer, each building on the previous. Use `FadeIn` with `shift` for a clean entrance.

```python
class BuildUp(Scene):
    def construct(self):
        title = Text("Key Concepts", font_size=40).to_edge(UP)
        self.play(Write(title))

        items = VGroup(*[
            Text(f"Concept {i+1}", font_size=30) for i in range(4)
        ]).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(title, DOWN, buff=0.8)

        for item in items:
            self.play(FadeIn(item, shift=RIGHT * 0.5))
            self.wait(0.3)

        # Then highlight one
        self.play(items[1].animate.set_color(YELLOW).scale(1.1))
        self.wait()
```

## 7. Before/After Transform

Show one state, transform it into another, then optionally revert.

```python
class BeforeAfter(Scene):
    def construct(self):
        circle = Circle(radius=2, color=BLUE, fill_opacity=0.5)
        self.play(Create(circle))

        # Save state for later restoration
        circle.save_state()

        # Transform to new state
        self.play(
            circle.animate.stretch(2, 0).set_color(RED).shift(RIGHT),
            run_time=2
        )
        self.wait()

        # Restore original
        self.play(Restore(circle), run_time=2)
        self.wait()
```

## 8. Data Visualization with BarChart

Animate bar chart data changes for showing trends or comparisons.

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

        # Animate to new values
        self.play(chart.animate.change_bar_values([5, 3, 8, 2, 6]))
        self.wait()
```

## 9. Title Card and Section Transition

Open with a title, fade it out, then begin content.

```python
class WithTitleCard(Scene):
    def construct(self):
        # Title card
        title = Text("The Pythagorean Theorem", font_size=48)
        subtitle = Text("A Visual Proof", font_size=28, color=GRAY)
        title_group = VGroup(title, subtitle).arrange(DOWN, buff=0.3)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP * 0.3))
        self.wait(1.5)
        self.play(FadeOut(title_group, shift=UP))

        # Now begin main content
        self.next_section("Main Content")
        # ... rest of scene
```

## 10. Scene Structure Best Practices

- **Timing**: Use `self.wait(0.5)` between quick transitions, `self.wait(1-2)` after important steps.
- **End frame**: Always end with `self.wait(2)` so the final state is visible.
- **Section markers**: Use `self.next_section("name")` to divide long scenes into logical parts.
- **Object grouping**: Create `VGroup` for related objects early — makes positioning and batch operations cleaner.
- **Color palette**: Pick 3-4 colors max per scene. Use shade variants (e.g., `BLUE`, `BLUE_D`, `BLUE_E`) for related objects.
- **Font sizes**: Title ~48, body text ~30-36, labels ~24, small annotations ~18-20.
- **Screen space**: The frame is ~14.2 wide by 8 tall. Keep content within inner ~12x6 to avoid edge clipping.
- **run_time**: Quick transitions 0.5-1s, main animations 2-3s, complex transforms 3-5s.
