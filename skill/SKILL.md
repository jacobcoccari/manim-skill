---
name: animate
description: >-
  This skill should be used when the user asks to "create an animation",
  "animate a scene", "make a manim video", "visualize a concept",
  "render an animation", "create a math animation",
  "show me an animation of", or uses the /animate command.
version: 0.2.0
allowed-tools: Bash, Read, Write, Edit, Glob
argument-hint: "[description of the scene or animation to create]"
---

# Manim Animation Generator

Generate and render ManimCE (Community Edition, version ≥ 0.19) animations from natural-language descriptions. The user's request is in `$ARGUMENTS`. Translate it into a complete, runnable Manim scene, render it, and open the output.

## Prerequisites

Before generating any scene, verify the environment:

1. `which manim` must print a path. Then `manim --version` must start with "Manim Community". If it says ManimGL or "manimlib", the wrong fork is installed — fix with `pip uninstall manimgl && pip install --upgrade "manim>=0.19"`.
2. macOS system deps: `brew list cairo pango ffmpeg` (install if missing).
3. LaTeX pre-flight (only needed if the scene uses `Tex`/`MathTex`): `which latex && dvisvgm --version`. On macOS, install with `brew install --cask mactex-no-gui`.
4. `mkdir -p ./manim_output` in the current working directory.

## Configuration from `$ARGUMENTS`

Parse these from the user's description. Use defaults otherwise.

**Quality** (default: low for drafts — render fast, upgrade only on request):
- No mention of quality OR user says "low"/"draft" → `-ql` (480p, 15fps; ~3-8s render)
- User says "medium" → `-qm` (720p, 30fps)
- User says "high" or "hd" → `-qh` (1080p, 60fps)
- User says "4k" or "production" → `-qk` (2160p, 60fps)

**Format**:
- User says "gif" → `--format gif`
- User says "last frame", "png", "still", or "static diagram" → `-s` (saves last frame as PNG — 10× faster than video, preferred for static content)
- Otherwise → mp4

**Background**:
- User says "white background" → `-c WHITE`
- User says "transparent" → `-t`
- Otherwise → default black

## Decide: motion, or a static diagram?

Not everything benefits from motion. If the request is fundamentally about a *labeled picture* (a diagram, a snapshot of a formula, a flowchart), render with `-s` as a single frame. Signs the user wants a still:

- Words like "diagram", "illustration", "labeled figure", "chart".
- No verbs of change: "morph", "reveal", "trace", "animate", "move".

When in doubt, default to an animation — but don't pad it with purposeless motion (decorative rotation, idle bouncing). Every movement in the scene should carry meaning; if you can't finish "this motion shows that…" in 8 words, cut it.

## Scene Generation

Generate a complete Python file following these rules strictly:

1. **Import**: Always `from manim import *`. Never `from manimlib import *`.
2. **One class per file** inheriting from `Scene` (or `ThreeDScene` for 3D, `MovingCameraScene` for camera movement).
3. **Class name**: Descriptive PascalCase based on content (`PythagoreanProof`, `SineWaveTrace`).
4. **Method must be named exactly `construct`** — any other name silently produces a black frame.
5. **Build, animate, hold** — the canonical 3-phase Scene structure:
   ```python
   def construct(self):
       # 1. Build (instant, no play calls)
       axes = Axes(...)
       graph = axes.plot(...)
       # 2. Animate (one logical beat per self.play)
       self.play(Create(axes))
       self.play(Create(graph), run_time=2)
       # 3. Hold the final frame
       self.wait(2)
   ```
6. **End every scene** with `self.wait(1)` or `self.wait(2)` so the final frame is visible.
7. **Group related objects** with `VGroup` early; lay them out with `arrange()` / `arrange_in_grid()`, then `to_edge()` / `to_corner()` / `next_to()`. Avoid manual `shift(LEFT*3 + UP*2)` math.
8. **LaTeX**: always use raw strings — `MathTex(r"\frac{d}{dx} x^2 = 2x")`. The `r` is non-negotiable.
9. **Math vs text mode**: `MathTex` wraps in math mode automatically. `Tex` is text mode — use it for prose, with `$...$` for inline math: `Tex(r"The area is $\pi r^2$")`.

## Canonical Patterns (use these, not ad-hoc alternatives)

**Equation rearrangement** → `TransformMatchingTex` with `{{ ... }}` to isolate tokens that should match between steps:
```python
eq1 = MathTex("{{a}}^2", "+", "{{b}}^2", "=", "{{c}}^2")
eq2 = MathTex("{{a}}^2", "=", "{{c}}^2", "-", "{{b}}^2")
self.play(TransformMatchingTex(eq1, eq2))
```
This is the single highest-leverage pattern for math explainers. Shared tokens slide; new ones fade in.

**A value drives multiple mobjects** → `ValueTracker` + `add_updater`:
```python
t = ValueTracker(0)
dot.add_updater(lambda m: m.move_to(axes.c2p(t.get_value(), f(t.get_value()))))
self.play(t.animate.set_value(5), run_time=3)
```

**A mobject needs structural rebuild when another changes** (brace around a changing line, graph of a changing function) → `always_redraw`:
```python
brace = always_redraw(lambda: Brace(line, UP))
graph = always_redraw(lambda: axes.plot(lambda x: np.sin(freq.get_value() * x)))
```

**Morphing one mobject into another**:
- `ReplacementTransform(A, B)` — default choice; source removed, target kept in scene.
- `Transform(A, B)` — only when you want to reuse the `A` reference (it now looks like `B`); do NOT reference `B` after — it's discarded.
- `TransformFromCopy(A, B)` — both remain, visual "derived from" metaphor.

**Focusing viewer attention on part of an equation** → `SurroundingRectangle` moved via `ReplacementTransform`:
```python
box1 = SurroundingRectangle(eq[0], color=YELLOW)
box2 = SurroundingRectangle(eq[2], color=YELLOW)
self.play(Create(box1))
self.play(ReplacementTransform(box1, box2))
```

**Camera zoom/pan (2D)** → inherit from `MovingCameraScene`, then `self.camera.frame.save_state()` / `.animate.scale(0.5).move_to(target)` / `Restore(self.camera.frame)`. Not available on plain `Scene`.

## Pacing (from 3b1b-style production practice)

- **Beats, not streams.** Each `self.play` is one idea. Between beats, use `self.wait(0.5)` to `self.wait(1.5)` to give viewers parse time.
- **`run_time` defaults**:
  - Quick emphasis / color change: `run_time=0.5`
  - Standard fade/write: `run_time=1` (default)
  - Equation rearrangement, graph morphs: `run_time=2` to `3`
  - Long `LaggedStart` reveals: `run_time=3` to `5`, with `lag_ratio=0.1-0.2`
  - Don't exceed 5s on a single play — attention drifts.
- **Wait BEFORE reveals, not just after.** Show a setup, `self.wait(1)`, then reveal. The pause creates landing.
- **Pick 3-4 colors max per scene.** Canonical palette: `BLUE` (known), `YELLOW` (current focus), `RED` (wrong/negative/difference), `GREEN` or `TEAL` (generalized/transformed), `GREY` (backgrounded context). Use `_A`-`_E` shade variants for depth cueing.
- **Backgrounding.** When new content enters, shift the old to an edge and fade it to ~0.4 opacity: `self.play(old.animate.to_edge(UP).set_opacity(0.4))`.

## Screen geometry

The frame is 14.22 units wide by 8 tall. Origin is the center. Upper-left corner is roughly `(-7.11, 4, 0)`. `Text(font_size=48)` spans about 2 units. Keep content within the inner 12×6 area to avoid edge clipping.

## File Naming and Output

1. Get a timestamp: `date +%Y%m%d_%H%M%S`.
2. Write the scene to `./manim_output/scene_<timestamp>.py` via the Write tool.

## Rendering

```bash
cd ./manim_output && manim render <quality_flag> <format_flags> --media_dir ./media scene_<timestamp>.py <ClassName>
```

- Capture stdout and stderr.
- On success, manim prints `File ready at <path>`. Extract that path with grep/sed, `open "<path>"`, and report it to the user.
- On failure, diagnose (see below), fix the file via Edit, re-render. Allow up to 2 retries; after that, show the user the full error and ask.

**Always render at `-ql` first** unless the user specifically asked for higher. Fast feedback beats one pretty render that fails.

## Critical ManimCE Gotchas

These are the actual sharp edges — read carefully before generating.

### ManimGL vs ManimCE API differences

Training data contains both APIs. Never use ManimGL names.

| Wrong (ManimGL) | Correct (ManimCE) |
|---|---|
| `ShowCreation(mob)` | `Create(mob)` |
| `TexText("text")` | `Tex(r"text")` |
| `axes.get_graph(func)` | `axes.plot(func)` |
| `self.frame.animate` | `self.camera.frame.animate` (requires `MovingCameraScene`) |
| `from manimlib import *` | `from manim import *` |
| `mob.set_backstroke()` | `BackgroundRectangle(mob)` or `Text(..., stroke_color=BLACK, stroke_width=5)` |
| `mob.fix_in_frame()` | `self.add_fixed_in_frame_mobjects(mob)` |
| `DEG` | `DEGREES` |
| `GlowDot()` / `TrueDot()` | `Dot()` |
| `scene.embed()` | No equivalent; use Jupyter `%%manim` magic |
| `f_always(mob.method, func)` | `mob.add_updater(lambda m: m.method(func()))` |
| `InteractiveScene` | `Scene` |

### Animation traps

- **`.animate` interpolates start↔end states.** For rotations ≥ 90°, the interpolation "shortcut" produces no visible motion. Use `Rotate(mob, PI)`, not `mob.animate.rotate(PI)`. Same for `scale(-1)` — use `Rotate` or `Flip`.
- **`Transform(A, B)` keeps `A`, discards `B`.** After the call, reference `A` (which now looks like `B`). Want `B` to be the scene object? Use `ReplacementTransform(A, B)`.
- **Remove updaters before a `Transform` on the same mobject.** Otherwise the updater fires during the transform and fights it. Call `mob.clear_updaters()` first.
- **`MathTex` submobject indices don't always match token order.** During development, add `self.add(index_labels(eq[0]))` temporarily to see the actual layout, then index accordingly.
- **`TransformMatchingTex` needs isolated tokens.** Either use `MathTex("{{a}}^2", "+", "{{b}}^2")` (explicit `{{ }}` groups, with leading whitespace before `{{` — required post-0.20) or pass `substrings_to_isolate="x"` to `MathTex`. Without isolation, whole strings must match exactly.

### LaTeX traps

- **Always raw strings**: `r"\frac{d}{dx}"`. A regular string `"\frac{d}{dx}"` breaks because `\f` is an escape sequence.
- **`MathTex` is math mode; `Tex` is text mode.** `Tex("E = mc^2")` renders italicized prose, not math. `MathTex("Hello")` renders mushed math-italics. Mixed text+math: `Tex(r"The area is $\pi r^2$")`.
- **`set_color_by_tex` needs exact substring match.** If it's silently not coloring: the token isn't a separate submobject. Fix with `substrings_to_isolate=` or `{{ }}` splits.
- **`t2c` on `Text` breaks on ligatures** (fi, fl). Pass `disable_ligatures=True` when coloring substrings.
- **LaTeX errors dump ~50 lines of log.** Grep stderr for `! ` — that line is the actual error, usually 5-10 lines above.

### Axes traps

- `x_range=[min, max, step]` — step must be positive, max > min.
- `axes.c2p(x, y)` converts coordinates → screen point. `axes.p2c(point)` converts the other way. Raw `[1, 2, 0]` coordinates are screen-space, not axis-space.
- `axes.plot(f)` — not `axes.get_graph` (that's ManimGL).

### Environment traps

- `manim --version` not starting with "Manim Community" = wrong fork. Fix: `pip uninstall manimgl && pip install manim`.
- Anaconda ships an incompatible `cairo`. Use `conda install -c conda-forge pycairo`, or prefer a plain venv / `uv venv`.
- Missing `latex` or `dvisvgm` → LaTeX rendering silently fails. On macOS: `brew install --cask mactex-no-gui`.
- A method named anything other than `construct` produces a black frame with no error.

## Error Recovery Flow

On render failure:

1. **LaTeX error** (`! LaTeX Error`, `! Undefined control sequence`, `MathTex.__init__` traceback): grep stderr for `! ` to find the real line. Check for: non-raw string, `\frac` in `Tex` (should be `MathTex`), unescaped `%`, nested `{}` confusing the parser. If `\frac` keeps failing, swap to `{num \over denom}`.
2. **`AttributeError: module 'manim' has no attribute`** — a ManimGL name. Consult the table above and `references/manim-api.md`.
3. **`TypeError` in animation** — passed a mobject where an Animation was expected, or vice versa.
4. **`ValueError` in `Axes`** — bad `x_range` / `y_range`; step must be positive, max > min.
5. **Silent success, empty video** — `construct` spelled wrong, or only `self.add()` with no `self.play()` (no animation = 0-frame video).
6. **"There are no scenes inside that module"** — class doesn't inherit from a `Scene` subclass, or wrong fork (`manimgl` installed).

Fix via Edit, re-render. After 2 failed retries, surface the error to the user.

## Reference Materials

For anything non-trivial, read these before generating:

- **`references/manim-api.md`** — Quick-reference for the 30 most-used classes/methods. Read for Axes, 3D, updaters, transforms.
- **`references/patterns.md`** — Skeleton code for common educational patterns: equation derivation, function-plot-with-tracer, before/after comparison, title-card transition.
- **`examples/`** — 12 canonical, runnable scenes (mostly from the official ManimCE example gallery or ported from 3b1b-style visualizations). Read before generating complex scenes; match the patterns you see.
  - `01_shape_transforms.py` — basic 2D shapes, `.animate`, `ReplacementTransform`
  - `02_equation_morphing.py` — `TransformMatchingTex` with `{{ }}` isolation
  - `03_function_plotting.py` — `Axes`, `plot`, `get_graph_label`, vertical reference line
  - `04_value_tracker.py` — canonical `ValueTracker` + updater pattern (argmin search)
  - `05_riemann_integral.py` — integration via refining Riemann rectangles (3b1b-style)
  - `06_matrix_transform.py` — `ApplyMatrix` on `NumberPlane` (Essence of Linear Algebra)
  - `07_sine_from_circle.py` — sine wave unwound from a unit circle, with `always_redraw`
  - `08_3d_surface.py` — `ThreeDScene`, `Surface`, `begin_ambient_camera_rotation`
  - `09_moving_camera.py` — `MovingCameraScene` zoom + follow
  - `10_vector_field.py` — `StreamLines` continuous flow (differential-equations aesthetic)
  - `11_bar_chart.py` — `BarChart.animate.change_bar_values` for data viz
  - `12_moving_angle.py` — `Angle` + `ValueTracker` + `become` updaters for geometry

When the user's request is similar to an example, prefer adapting that example over generating from scratch.
