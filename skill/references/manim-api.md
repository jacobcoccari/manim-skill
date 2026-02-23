# ManimCE API Reference

Comprehensive quick-reference for Manim Community Edition. All code uses `from manim import *`.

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
        self.play(self.camera.frame.animate.scale(0.5))
```

Scene methods:
- `self.play(*animations, run_time=1, rate_func=smooth)` — play animations
- `self.wait(duration=1)` — pause
- `self.add(*mobjects)` / `self.remove(*mobjects)` — instant show/hide
- `self.bring_to_front(*mobjects)` / `self.bring_to_back(*mobjects)` — z-order
- `self.next_section("name")` — section boundary marker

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
Polygon(UP, RIGHT, DOWN + LEFT)  # arbitrary vertices
Star(n=5, outer_radius=2, inner_radius=1)
```

### Lines and Arrows

```python
Line(start=LEFT, end=RIGHT)
DashedLine(start=LEFT, end=RIGHT, dash_length=0.2)
Arrow(start=LEFT, end=RIGHT, buff=0)
DoubleArrow(start=LEFT, end=RIGHT)
Vector(direction=RIGHT, buff=0)  # arrow from ORIGIN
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
Text("Colors", t2c={"Col": RED, "ors": BLUE})  # color by substring
MarkupText('<span color="red">red</span> text')  # Pango markup
```

### LaTeX Math

```python
# Math mode — always in math environment
MathTex(r"\frac{d}{dx} x^2 = 2x")
MathTex(r"E = mc^2", font_size=72)

# Multi-part for selective coloring
eq = MathTex(r"a^2", "+", r"b^2", "=", r"c^2")
eq[0].set_color(RED)   # "a^2" in red
eq.set_color_by_tex("b^2", BLUE)

# Mixed text and math
Tex(r"The area is $\pi r^2$")

# Custom LaTeX packages
template = TexTemplate()
template.add_to_preamble(r"\usepackage{amssymb}")
MathTex(r"\mathbb{R}", tex_template=template)
```

### Other Text Mobjects

```python
Title("My Title", include_underline=True)
BulletedList("Point 1", "Point 2", "Point 3")
```

## Styling

```python
mob.set_color(RED)
mob.set_fill(BLUE, opacity=0.5)
mob.set_stroke(color=GREEN, width=3, opacity=1)
mob.set_opacity(0.7)
mob.scale(2)
mob.rotate(PI / 4)  # radians
mob.rotate(45 * DEGREES)  # using DEGREES constant
mob.flip(axis=RIGHT)
mob.set_z_index(10)  # drawing order
```

## Positioning

### Direction Constants

```python
UP    = [0, 1, 0]     DOWN  = [0, -1, 0]
RIGHT = [1, 0, 0]     LEFT  = [-1, 0, 0]
OUT   = [0, 0, 1]     IN    = [0, 0, -1]
ORIGIN = [0, 0, 0]
UL = UP + LEFT    UR = UP + RIGHT
DL = DOWN + LEFT  DR = DOWN + RIGHT
```

### Positioning Methods

```python
mob.shift(RIGHT * 2)                         # relative move
mob.move_to(ORIGIN)                          # absolute position
mob.move_to(other_mob)                       # move to another mob's center
mob.next_to(other_mob, RIGHT, buff=0.5)      # place adjacent
mob.to_edge(UP, buff=0.5)                    # snap to screen edge
mob.to_corner(UL, buff=0.5)                  # snap to corner
mob.align_to(other_mob, UP)                  # align top edges
mob.center()                                 # center on screen
```

### Groups and Arrangement

```python
group = VGroup(mob1, mob2, mob3)
group.arrange(RIGHT, buff=0.5)               # horizontal row
group.arrange(DOWN, buff=0.3, center=True)   # vertical column
group.arrange_in_grid(rows=2, buff=0.5)      # grid layout

# Access children
group[0]                                     # first child
group[1:]                                    # slice
```

### Info Methods

```python
mob.get_center()
mob.get_top() / get_bottom() / get_left() / get_right()
mob.get_corner(UR)
mob.get_width() / get_height()
mob.get_start() / get_end()  # for lines/paths
```

## Animations

### Creation

```python
Create(mob)                    # draws stroke, then fills
Write(mob)                     # handwriting effect
DrawBorderThenFill(mob)        # border first, then fill
FadeIn(mob)                    # simple fade
FadeIn(mob, shift=UP)          # fade in sliding from below
FadeIn(mob, shift=LEFT * 2)    # fade in sliding from right
GrowFromCenter(mob)
GrowFromEdge(mob, DOWN)
GrowFromPoint(mob, point)
SpinInFromNothing(mob)
AddTextLetterByLetter(text_mob, time_per_char=0.1)
```

### Removal

```python
FadeOut(mob)
FadeOut(mob, shift=DOWN)
Uncreate(mob)                  # reverse of Create
Unwrite(mob)                   # reverse of Write
ShrinkToCenter(mob)
```

### Transform

```python
Transform(source, target)                     # morphs source into target shape
ReplacementTransform(source, target)          # source removed, target added
TransformFromCopy(source, target)             # keeps source, animates copy to target
TransformMatchingTex(tex1, tex2)              # aligns matching LaTeX substrings
TransformMatchingShapes(mob1, mob2)           # aligns matching shapes
ClockwiseTransform(source, target)
CounterclockwiseTransform(source, target)
FadeTransform(source, target)                 # cross-fade morph

# MoveToTarget pattern
mob.generate_target()
mob.target.shift(UP * 2).set_color(RED)
self.play(MoveToTarget(mob))

# Save/Restore
mob.save_state()
self.play(mob.animate.shift(UP).set_color(RED))
self.play(Restore(mob))
```

### Emphasis / Indication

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
MoveAlongPath(mob, path, rate_func=linear)
Rotate(mob, angle=PI, about_point=ORIGIN)
```

### Composition

```python
# Play simultaneously
AnimationGroup(FadeIn(mob1), Create(mob2))
self.play(FadeIn(mob1), Create(mob2))  # equivalent shorthand

# Play in sequence
Succession(FadeIn(mob1), FadeIn(mob2), FadeIn(mob3))

# Staggered start
LaggedStart(FadeIn(mob1), FadeIn(mob2), FadeIn(mob3), lag_ratio=0.2)
LaggedStartMap(FadeIn, group, lag_ratio=0.1)  # applies anim to each child
```

### The `.animate` Syntax

```python
# Animate any method call
self.play(mob.animate.shift(UP * 2))
self.play(mob.animate.set_color(RED))
self.play(mob.animate.scale(2).rotate(PI / 4))  # chain methods
self.play(mob.animate.set_fill(BLUE, opacity=0.5), run_time=2)
```

### Rate Functions

```python
smooth          # default — slow in, slow out
linear          # constant speed
there_and_back  # forward then reverse
rush_into       # fast start, slow end
rush_from       # slow start, fast end
double_smooth   # extra smooth
wiggle          # oscillation

self.play(mob.animate.shift(RIGHT * 3), rate_func=linear, run_time=2)
```

## Axes and Graphing

### Creating Axes

```python
axes = Axes(
    x_range=[-5, 5, 1],       # [min, max, step]
    y_range=[-3, 3, 1],
    x_length=10,               # screen width in manim units
    y_length=6,
    axis_config={"include_numbers": True, "color": BLUE},
    tips=True,                 # arrow tips on axes
)
labels = axes.get_axis_labels(x_label="x", y_label="f(x)")
```

### Plotting Functions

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

### Coordinate Conversion

```python
point = axes.coords_to_point(2, 3)    # or axes.c2p(2, 3)
coords = axes.point_to_coords(point)   # or axes.p2c(point)
```

### Graphing Extras

```python
area = axes.get_area(graph, x_range=[0, PI], color=BLUE, opacity=0.5)
riemann = axes.get_riemann_rectangles(graph, x_range=[0, PI], dx=0.2, color=[BLUE, GREEN])
v_line = axes.get_vertical_line(axes.c2p(2, 0), color=YELLOW)
h_line = axes.get_horizontal_line(axes.c2p(0, 1), color=YELLOW)
```

### NumberPlane

```python
plane = NumberPlane(
    x_range=[-7, 7], y_range=[-4, 4],
    background_line_style={"stroke_color": TEAL, "stroke_width": 1}
)
```

### NumberLine

```python
nl = NumberLine(x_range=[-5, 5, 1], length=10, include_numbers=True, include_tip=True)
dot = Dot(nl.number_to_point(3))  # or nl.n2p(3)
```

### BarChart

```python
chart = BarChart(
    values=[3, 5, 2, 8],
    bar_names=["A", "B", "C", "D"],
    y_range=[0, 10, 2],
    bar_colors=[RED, BLUE, GREEN, YELLOW],
)
# Animate value changes
self.play(chart.animate.change_bar_values([5, 3, 7, 4]))
```

## ValueTracker and Updaters

### ValueTracker

```python
tracker = ValueTracker(0)
self.play(tracker.animate.set_value(5), run_time=3)
current = tracker.get_value()
```

### always_redraw

```python
# Re-creates the mobject every frame
line = always_redraw(lambda: Line(
    axes.c2p(0, 0),
    axes.c2p(tracker.get_value(), tracker.get_value()**2),
    color=YELLOW
))
self.add(line)
self.play(tracker.animate.set_value(3), run_time=2)
```

### Manual Updaters

```python
dot = Dot()
label = DecimalNumber(0, num_decimal_places=2)
label.add_updater(lambda m: m.set_value(tracker.get_value()))
label.add_updater(lambda m: m.next_to(dot, UP))
self.add(label)

# Time-based updater
mob.add_updater(lambda m, dt: m.rotate(dt * PI))

# Remove updater
mob.clear_updaters()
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
```

3D mobjects: `Sphere`, `Cube`, `Cylinder`, `Cone`, `Torus`, `Arrow3D`, `Line3D`, `Dot3D`

Fixed 2D overlays in 3D: `self.add_fixed_in_frame_mobjects(text_mob)`

## Camera Movement (2D)

```python
class CamScene(MovingCameraScene):
    def construct(self):
        self.camera.frame.save_state()
        self.play(self.camera.frame.animate.scale(0.5).move_to(target))
        self.wait()
        self.play(Restore(self.camera.frame))
```

## Colors

Named colors with shade variants (A=lightest, E=darkest):
`RED`, `RED_A` .. `RED_E`, `BLUE`, `BLUE_A` .. `BLUE_E`, `GREEN`, `GREEN_A` .. `GREEN_E`,
`YELLOW`, `YELLOW_A` .. `YELLOW_E`, `TEAL`, `PURPLE`, `MAROON`, `GOLD`, `ORANGE`, `PINK`

Neutrals: `WHITE`, `BLACK`, `GRAY` (or `GREY`), `LIGHT_GRAY`, `DARK_GRAY`

Hex: `"#FF6347"` or `ManimColor("#FF6347")`

## Mathematical Constants

```python
PI            # 3.14159...
TAU           # 2 * PI = 6.28318...
DEGREES       # PI / 180 — multiply angles: 45 * DEGREES
```

## Buffers

```python
SMALL_BUFF     = 0.1
MED_SMALL_BUFF = 0.25
MED_LARGE_BUFF = 0.5
LARGE_BUFF     = 1.0
DEFAULT_MOBJECT_TO_EDGE_BUFFER = 0.5
```

## CLI Quick Reference

```bash
manim render -ql file.py Scene     # 480p 15fps (fast draft)
manim render -qm file.py Scene     # 720p 30fps (default)
manim render -qh file.py Scene     # 1080p 60fps
manim render -qk file.py Scene     # 4K 60fps
manim render --format gif file.py Scene
manim render -s file.py Scene      # last frame only (PNG)
manim render -c WHITE file.py Scene  # white background
manim render -t file.py Scene      # transparent background
manim render --media_dir ./media file.py Scene  # custom output dir
```
