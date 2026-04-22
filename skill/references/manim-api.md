# ManimCE API Reference

Quick-reference for Manim Community Edition (≥ 0.19). All code uses `from manim import *`.

## Scene Classes

```python
class MyScene(Scene):
    def construct(self):
        pass

class My3DScene(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=75 * DEGREES, theta=-45 * DEGREES)

class MyCameraScene(MovingCameraScene):
    def construct(self):
        self.camera.frame.save_state()
        self.play(self.camera.frame.animate.scale(0.5))
```

Scene methods:
- `self.play(*animations, run_time=1, rate_func=smooth)` — play animations.
- `self.wait(duration=1)` — hold the current frame.
- `self.add(*mobjects)` / `self.remove(*mobjects)` — instant show/hide, no animation.
- `self.bring_to_front(*mobjects)` / `self.bring_to_back(*mobjects)` — adjust z-order.
- `self.next_section(name="...")` — logical chapter boundary; combine with `--save_sections`.

## High-Leverage Core (these 30 cover ~90% of animations)

**Shapes:** `Circle`, `Square`, `Rectangle`, `Triangle`, `Polygon`, `Line`, `Arrow`, `Dot`.
**Text:** `Text`, `MathTex`, `Tex`, `DecimalNumber`.
**Grouping:** `VGroup` (use this by default), `Group` (for non-vectorized mobjects).
**Coordinate systems:** `Axes`, `NumberPlane`, `NumberLine`.
**3D:** `ThreeDAxes`, `Sphere`, `Surface`, plus `self.set_camera_orientation`, `self.begin_ambient_camera_rotation`, `self.add_fixed_in_frame_mobjects`.
**Creation animations:** `Create`, `Write`, `FadeIn`, `DrawBorderThenFill`, `GrowFromCenter`, `SpiralIn`.
**Removal animations:** `FadeOut`, `Uncreate`.
**Transform animations:** `Transform`, `ReplacementTransform`, `TransformFromCopy`, `TransformMatchingTex`, `ApplyMatrix`.
**Movement animations:** `Rotate`, `MoveAlongPath`, `MoveToTarget`.
**Emphasis animations:** `Indicate`, `Circumscribe`, `FocusOn`, `Flash`.
**Composition:** `AnimationGroup`, `LaggedStart`, `Succession`.
**Dynamic:** `ValueTracker`, `always_redraw`, `add_updater`.
**Positioning:** `move_to`, `shift`, `next_to`, `to_edge`, `to_corner`, `arrange`.
**Styling:** `set_color`, `set_fill`, `set_stroke`, `set_opacity`.
**Annotation:** `Brace`, `SurroundingRectangle`, `Underline`.

## Geometry Mobjects

### Shapes

```python
Circle(radius=1, color=WHITE, fill_opacity=0, stroke_width=4)
Dot(point=ORIGIN, radius=0.08, color=WHITE)
Ellipse(width=2, height=1)
Arc(radius=1, start_angle=0, angle=PI/2)
Annulus(inner_radius=1, outer_radius=2)
Sector(outer_radius=1, angle=TAU/4)

Square(side_length=2, color=WHITE)
Rectangle(width=4, height=2)
RoundedRectangle(corner_radius=0.5, width=4, height=2)
Triangle()
RegularPolygon(n=6)
Polygon(UP, RIGHT, DOWN + LEFT)
Star(n=5, outer_radius=2, inner_radius=1)
```

### Lines and Arrows

```python
Line(start=LEFT, end=RIGHT)
DashedLine(start=LEFT, end=RIGHT, dash_length=0.2)
Arrow(start=LEFT, end=RIGHT, buff=0)
DoubleArrow(start=LEFT, end=RIGHT)
Vector(direction=RIGHT, buff=0)      # arrow from ORIGIN
CurvedArrow(start_point=LEFT, end_point=RIGHT)
```

### Annotations

```python
Brace(mobject, direction=DOWN)
BraceBetweenPoints(point_1=LEFT, point_2=RIGHT)
SurroundingRectangle(mobject, buff=0.1, color=YELLOW)
BackgroundRectangle(mobject, color=BLACK, fill_opacity=0.75)
Underline(mobject)
Cross(mobject, stroke_color=RED)
```

### Angles

```python
line1 = Line(ORIGIN, RIGHT)
line2 = Line(ORIGIN, UP)
angle = Angle(line1, line2, radius=0.5)
right_angle = RightAngle(line1, line2, length=0.3)
```

## Text and Math

### Plain Text (no LaTeX required)

```python
Text("Hello World", font_size=48, color=WHITE)
Text("Styled", font="Arial", weight=BOLD, slant=ITALIC)
Text("Colors", t2c={"Col": RED, "ors": BLUE}, disable_ligatures=True)
MarkupText('<span color="red">red</span> text')
```

`disable_ligatures=True` is needed for `t2c` to work reliably when text contains "fi", "fl", etc.

### LaTeX Math

**`MathTex` is math mode; `Tex` is text mode.** Always use raw strings.

```python
# Math — always wrapped in math mode
MathTex(r"\frac{d}{dx} x^2 = 2x")
MathTex(r"E = mc^2", font_size=72)

# Multi-part for selective coloring
eq = MathTex(r"a^2", "+", r"b^2", "=", r"c^2")
eq[0].set_color(RED)                # color by index
eq.set_color_by_tex("b^2", BLUE)    # color by substring (needs isolation)

# Pre-isolate substrings so set_color_by_tex works
MathTex(r"e^x + \pi", substrings_to_isolate="x")

# {{ }} splits — must have leading whitespace before {{ (post-0.20 rule).
# Canonical pattern for TransformMatchingTex:
eq1 = MathTex("{{a}}^2", "+", "{{b}}^2", "=", "{{c}}^2")
eq2 = MathTex("{{a}}^2", "=", "{{c}}^2", "-", "{{b}}^2")

# Mixed prose + math
Tex(r"The area is $\pi r^2$")

# Custom LaTeX packages
template = TexTemplate()
template.add_to_preamble(r"\usepackage{amssymb}")
MathTex(r"\mathbb{R}", tex_template=template)
```

During development, inspect `MathTex` submobject layout:
```python
self.add(index_labels(eq[0]))
```

### Other text mobjects

```python
Title("My Title", include_underline=True)
BulletedList("Point 1", "Point 2", "Point 3")
DecimalNumber(3.14, num_decimal_places=2, font_size=30)
```

## Styling

```python
mob.set_color(RED)
mob.set_fill(BLUE, opacity=0.5)
mob.set_stroke(color=GREEN, width=3, opacity=1)
mob.set_opacity(0.7)
mob.scale(2)
mob.rotate(PI / 4)                  # radians
mob.rotate(45 * DEGREES)            # DEGREES = PI/180
mob.flip(axis=RIGHT)
mob.set_z_index(10)
```

## Positioning

### Direction constants

```python
UP    = [0, 1, 0]     DOWN  = [0, -1, 0]
RIGHT = [1, 0, 0]     LEFT  = [-1, 0, 0]
OUT   = [0, 0, 1]     IN    = [0, 0, -1]
ORIGIN = [0, 0, 0]
UL = UP + LEFT    UR = UP + RIGHT
DL = DOWN + LEFT  DR = DOWN + RIGHT
```

### Positioning methods

```python
mob.shift(RIGHT * 2)
mob.move_to(ORIGIN)
mob.move_to(other_mob)
mob.next_to(other_mob, RIGHT, buff=0.5)
mob.to_edge(UP, buff=0.5)
mob.to_corner(UL, buff=0.5)
mob.align_to(other_mob, UP)
mob.center()
```

Canonical positioning order: **create** → `VGroup(...).arrange(DIR, buff=...)` → `to_edge` / `to_corner` / `next_to`. Prefer this over manual `shift(LEFT*3 + UP*2)` math — it's more readable and more robust to layout changes.

### Groups and arrangement

```python
group = VGroup(mob1, mob2, mob3)
group.arrange(RIGHT, buff=0.5)
group.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
group.arrange_in_grid(rows=2, buff=0.5)

group[0]        # first child
group[1:]       # slice
```

### Info methods

```python
mob.get_center()
mob.get_top() / get_bottom() / get_left() / get_right()
mob.get_corner(UR)
mob.get_width() / get_height()
mob.get_start() / get_end()
```

## Animations

### Creation

```python
Create(mob)
Write(mob)                     # handwriting effect for text
DrawBorderThenFill(mob)
FadeIn(mob)
FadeIn(mob, shift=UP)          # slide in from below
GrowFromCenter(mob)
GrowFromEdge(mob, DOWN)
SpiralIn(mob)
AddTextLetterByLetter(text_mob, time_per_char=0.1)
```

### Removal

```python
FadeOut(mob)
FadeOut(mob, shift=DOWN)
Uncreate(mob)
ShrinkToCenter(mob)
```

### Transform

Decision tree:
- **Default choice** — `ReplacementTransform(A, B)`: source removed, `B` is in the scene afterward.
- **Reusing the reference** — `Transform(A, B)`: `A` now looks like `B`, `B` is discarded. Don't reference `B` after.
- **Keep both** — `TransformFromCopy(A, B)`: `A` stays, copy morphs to `B`.
- **Equation rearrangement** — `TransformMatchingTex(eq1, eq2)`: token-matching, use with `{{ }}` isolation.
- **Shape-based matching** — `TransformMatchingShapes(mob1, mob2)`: expensive, use for short text only.
- **Matrix-driven warp** — `ApplyMatrix(matrix, mob)`: applies 2x2 or 3x3 linear transformation.

```python
Transform(source, target, path_arc=PI/2)       # optional curved path
ReplacementTransform(source, target)
TransformFromCopy(source, target)
TransformMatchingTex(tex1, tex2)
ApplyMatrix([[1, 1], [0, 1]], number_plane)

# Save/restore pattern
mob.save_state()
self.play(mob.animate.shift(UP).set_color(RED))
self.play(Restore(mob))
```

### Emphasis / indication

```python
Indicate(mob, color=YELLOW, scale_factor=1.2)
Flash(point, color=YELLOW, line_length=0.2, num_lines=12)
FocusOn(point_or_mob, opacity=0.2)
Circumscribe(mob, shape=Rectangle, color=YELLOW)
ShowPassingFlash(mob.copy().set_color(YELLOW), time_width=0.3)
ApplyWave(mob)
Wiggle(mob)
```

### Movement

```python
Rotate(mob, angle=PI, about_point=ORIGIN)    # use for rotations ≥ 90°
MoveAlongPath(mob, path, rate_func=linear)
```

Do NOT use `mob.animate.rotate(PI)` for 180° rotations — `.animate` interpolates start↔end, and start == end visually means no motion. Use `Rotate(mob, PI)`.

### Composition

```python
# Parallel — same self.play call (or explicit AnimationGroup)
self.play(FadeIn(mob1), Create(mob2))
AnimationGroup(FadeIn(mob1), Create(mob2))

# Sequential
Succession(FadeIn(mob1), FadeIn(mob2), FadeIn(mob3))

# Staggered start (canonical for "reveal each item in sequence")
LaggedStart(FadeIn(mob1), FadeIn(mob2), FadeIn(mob3), lag_ratio=0.15)
LaggedStartMap(FadeIn, group, lag_ratio=0.1)
```

`lag_ratio`: 0 = fully parallel, 1 = fully sequential. Default 0.05 is too snappy; 0.1-0.3 reads better.

### The `.animate` syntax

For trivial property changes — shift, color, scale by < 90°.

```python
self.play(mob.animate.shift(UP * 2))
self.play(mob.animate.set_color(RED))
self.play(mob.animate.scale(2).rotate(PI / 4))  # chain methods
self.play(mob.animate.set_fill(BLUE, opacity=0.5), run_time=2)
```

Limitations: `.animate` interpolates initial → final states. For 180° rotations, `scale(-1)`, or anything where start visually equals end, use explicit `Rotate` / `Flip`.

### Rate functions

```python
smooth          # default — slow in, slow out
linear          # constant speed — use for MoveAlongPath, rotation, time-driven
there_and_back  # forward then reverse
rush_into       # fast start, slow end
rush_from       # slow start, fast end
double_smooth   # extra smooth

self.play(mob.animate.shift(RIGHT * 3), rate_func=linear, run_time=2)
```

## Axes and Graphing

### Creating axes

```python
axes = Axes(
    x_range=[-5, 5, 1],                        # [min, max, step]
    y_range=[-3, 3, 1],
    x_length=10,                                # screen width in manim units
    y_length=6,
    axis_config={"include_numbers": True, "color": BLUE},
    tips=True,
)
labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
```

### Plotting

```python
graph = axes.plot(lambda x: np.sin(x), color=RED, x_range=[-PI, PI])
label = axes.get_graph_label(graph, label=r"\sin(x)", x_val=PI/2, direction=UR)

# Parametric
curve = axes.plot_parametric_curve(
    lambda t: np.array([np.cos(t), np.sin(t), 0]),
    t_range=[0, TAU], color=GREEN
)

# Implicit
impl = axes.plot_implicit_curve(
    lambda x, y: x**2 + y**2 - 4, color=YELLOW
)
```

### Coordinate conversion

```python
point = axes.coords_to_point(2, 3)    # or axes.c2p(2, 3)
coords = axes.point_to_coords(point)  # or axes.p2c(point)
# v0.19+: axes @ (2, 3)  # shorthand for c2p
```

### Graphing extras

```python
area = axes.get_area(graph, x_range=[0, PI], color=BLUE, opacity=0.5)
riemann = axes.get_riemann_rectangles(graph, x_range=[0, PI], dx=0.2, color=[BLUE, GREEN])
v_line = axes.get_vertical_line(axes.c2p(2, 0), color=YELLOW)
h_line = axes.get_horizontal_line(axes.c2p(0, 1), color=YELLOW)
# Point on graph at x-value
point_on = axes.i2gp(2, graph)   # input-to-graph-point
```

### NumberPlane

```python
plane = NumberPlane(
    x_range=[-7, 7], y_range=[-4, 4],
    background_line_style={"stroke_color": TEAL, "stroke_width": 1}
)
# Apply a linear transformation to the plane
self.play(ApplyMatrix([[1, 1], [0, 2/3]], plane))
```

### NumberLine

```python
nl = NumberLine(x_range=[-5, 5, 1], length=10, include_numbers=True, include_tip=True)
dot = Dot(nl.number_to_point(3))      # or nl.n2p(3)
```

### BarChart

```python
chart = BarChart(
    values=[3, 5, 2, 8],
    bar_names=["A", "B", "C", "D"],
    y_range=[0, 10, 2],
    bar_colors=[RED, BLUE, GREEN, YELLOW],
)
# Animate value changes — labels don't auto-update; rebuild them.
self.play(chart.animate.change_bar_values([5, 3, 7, 4]))
```

## ValueTracker and Updaters

Decision tree:
- **Value changes over time** → `ValueTracker` + `add_updater(lambda m: m.set_value(tracker.get_value()))`.
- **Mobject follows another** (position/alignment) → `add_updater(lambda m: m.next_to(other, UP))`.
- **Mobject needs structural rebuild** (brace on changing line, graph of changing function) → `always_redraw(lambda: Brace(line, UP))`.
- **Physics / time-based motion** → `add_updater(lambda m, dt: m.rotate(dt * PI))` — two-arg lambda with `dt`.

```python
tracker = ValueTracker(0)
self.play(tracker.animate.set_value(5), run_time=3)
tracker.get_value()

# always_redraw — rebuilds every frame
line = always_redraw(lambda: Line(
    axes.c2p(0, 0),
    axes.c2p(tracker.get_value(), tracker.get_value()**2),
    color=YELLOW
))
self.add(line)

# Manual updaters
dot = Dot()
label = DecimalNumber(0, num_decimal_places=2)
label.add_updater(lambda m: m.set_value(tracker.get_value()))
label.add_updater(lambda m: m.next_to(dot, UP))

# Remove before Transform on the same mobject
mob.clear_updaters()
self.play(Transform(mob, new_mob))
```

## 3D Scenes

```python
class My3D(ThreeDScene):
    def construct(self):
        axes = ThreeDAxes()
        self.set_camera_orientation(phi=75 * DEGREES, theta=-45 * DEGREES)

        surface = Surface(
            lambda u, v: axes.c2p(u, v, np.sin(u) * np.cos(v)),
            u_range=[-PI, PI], v_range=[-PI, PI],
            resolution=(30, 30),
        )
        surface.set_style(fill_opacity=0.7)
        surface.set_fill_by_value(axes=axes, colorscale=[(RED, -1), (YELLOW, 0), (GREEN, 1)])

        self.add(axes, surface)
        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(5)
        self.stop_ambient_camera_rotation()
        self.wait()
```

3D mobjects: `Sphere`, `Cube`, `Cylinder`, `Cone`, `Torus`, `Arrow3D`, `Line3D`, `Dot3D`.

Fixed 2D overlays (labels that don't rotate with the camera): `self.add_fixed_in_frame_mobjects(text_mob)`.

## Camera Movement (2D)

```python
class CamScene(MovingCameraScene):
    def construct(self):
        self.camera.frame.save_state()
        self.play(self.camera.frame.animate.scale(0.5).move_to(target))
        self.wait()
        self.play(Restore(self.camera.frame))
```

Plain `Scene` has no `self.camera.frame` — you must inherit from `MovingCameraScene` for camera animation.

## Colors

Named colors with shade variants (`_A` lightest to `_E` darkest):
`RED`, `RED_A` .. `RED_E`, `BLUE`, `BLUE_A` .. `BLUE_E`, `GREEN`, `GREEN_A` .. `GREEN_E`,
`YELLOW`, `YELLOW_A` .. `YELLOW_E`, `TEAL`, `PURPLE`, `MAROON`, `GOLD`, `ORANGE`, `PINK`.

Neutrals: `WHITE`, `BLACK`, `GREY` (or `GRAY`), `LIGHT_GREY`, `DARK_GREY`, plus `GREY_A`..`GREY_E`.

Hex: `"#FF6347"` or `ManimColor("#FF6347")`.

Canonical palette pattern (3b1b-style):
- `BLUE` / `BLUE_D` — the thing we know / the main focus
- `YELLOW` — current focus / highlight
- `RED` — wrong / negative / difference
- `GREEN` or `TEAL` — generalized / transformed / correct
- `GREY` — backgrounded context

## Constants

```python
PI            # 3.14159...
TAU           # 2 * PI
DEGREES       # PI / 180 — multiply angles: 45 * DEGREES
```

## Buffers

```python
SMALL_BUFF     = 0.1
MED_SMALL_BUFF = 0.25
MED_LARGE_BUFF = 0.5
LARGE_BUFF     = 1.0
```

## Screen Geometry

- Frame width: 14.22 units. Frame height: 8 units. Origin at center.
- Upper-left corner: approximately (-7.11, 4, 0).
- `Text(font_size=48)` is about 2 units wide.
- Keep content within the inner 12×6 to avoid edge clipping.

## CLI Quick Reference

```bash
manim render -ql file.py Scene              # 480p 15fps (fast draft)
manim render -qm file.py Scene              # 720p 30fps
manim render -qh file.py Scene              # 1080p 60fps
manim render -qk file.py Scene              # 4K 60fps
manim render -pql file.py Scene             # preview after rendering
manim render --format gif file.py Scene
manim render -s file.py Scene               # save last frame as PNG (much faster for static diagrams)
manim render -c WHITE file.py Scene         # white background
manim render -t file.py Scene               # transparent background
manim render --media_dir ./media file.py Scene
manim render --save_sections file.py Scene  # per-section videos + manifest
manim render -n 3,7 file.py Scene           # render animations 3-7 only (debugging)
manim render --seed 42 file.py Scene        # reproducible randomness (v0.20+)
```
