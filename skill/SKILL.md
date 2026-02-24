---
name: animate
description: >-
  This skill should be used when the user asks to "create an animation",
  "animate a scene", "make a manim video", "visualize a concept",
  "render an animation", "create a math animation",
  "show me an animation of", or uses the /animate command.
version: 0.1.0
allowed-tools: Bash, Read, Write, Glob
argument-hint: "[description of the scene or animation to create]"
---

# Manim Animation Generator

Generate and render ManimCE (Community Edition) animations from natural language descriptions. The user's request is in `$ARGUMENTS`. Translate it into a complete, runnable Manim scene, render it, and return the output path.

## Prerequisites

Before generating any scene, verify the environment:

1. Check that `manim` is available: `which manim`. If missing, install: `pip install manim`.
2. On macOS, verify system dependencies exist: `brew list cairo pango ffmpeg 2>/dev/null`. If any are missing: `brew install cairo pango ffmpeg`.
3. Create the output directory if it doesn't exist: `mkdir -p ./manim_output`.

## Configuration

Parse these settings from the user's description in `$ARGUMENTS`. If not specified, use the defaults.

**Quality** (default: medium):
- User says "low quality" or "draft" → use `-ql` (480p, 15fps)
- User says nothing about quality → use `-qm` (720p, 30fps)
- User says "high quality" or "hd" → use `-qh` (1080p, 60fps)
- User says "4k" or "production" → use `-qk` (2160p, 60fps)

**Format** (default: mp4):
- User says "gif" → add `--format gif`
- User says "last frame", "png", or "still" → add `-s` (saves last frame as PNG)
- Otherwise → mp4 (no extra flag needed)

**Background** (default: black):
- User says "white background" → add `-c WHITE`
- User says "transparent" or "transparent background" → add `-t`
- Otherwise → default black background

## Scene Generation

Generate a complete Python file following these rules strictly:

1. **Import**: Always use `from manim import *`. Never use `from manimlib import *`.
2. **One class per file** inheriting from `Scene` (or `ThreeDScene` for 3D, `MovingCameraScene` for camera movement).
3. **Class name**: Descriptive PascalCase based on content (e.g., `PythagoreanTheorem`, `SineWavePlot`).
4. **All animation code** goes inside `def construct(self):`.
5. **Add comments** explaining each major section of the animation.
6. **End every scene** with `self.wait()` so the final frame is visible.
7. **Group related objects** with `VGroup` early for easier positioning.
8. **Use `.animate` syntax** for property animations: `self.play(mob.animate.shift(UP).set_color(RED))`.
9. **Use `always_redraw`** for objects that should update dynamically with a `ValueTracker`.

### Code Quality

- Use meaningful variable names (`title`, `equation`, `graph` — not `m1`, `obj`).
- Use color constants (`RED`, `BLUE_D`, `YELLOW`) not hex codes unless the user specifies exact colors.
- Set appropriate `run_time` for animations — fast transitions use 0.5-1s, main animations use 2-3s.
- Use `buff` parameter in `next_to()` and `arrange()` for clean spacing.
- For equations, use `MathTex` with raw strings: `MathTex(r"\frac{d}{dx} x^2 = 2x")`.

## File Naming and Output

1. Generate a timestamp: run `date +%Y%m%d_%H%M%S` in Bash.
2. Write the scene file to: `./manim_output/scene_<timestamp>.py`
3. Use the Write tool to create the file — do not use echo/heredoc.

## Rendering

After writing the scene file, render it:

```bash
cd ./manim_output && manim render <quality_flag> <format_flags> --media_dir ./media scene_<timestamp>.py <ClassName>
```

- Capture both stdout and stderr.
- On success: manim prints `File ready at <path>`. Extract that path and run `open <path>` to automatically open the output file for the user. Report the path as well.
- On failure: read the error, diagnose, fix the Python file, and re-render. Allow up to 2 retry attempts.

## ManimCE vs ManimGL — Critical Differences

The training data contains both APIs. NEVER use ManimGL patterns. Specific pitfalls:

| Wrong (ManimGL) | Correct (ManimCE) |
|---|---|
| `ShowCreation(mob)` | `Create(mob)` |
| `TexText("text")` | `Tex(r"text")` |
| `axes.get_graph(func)` | `axes.plot(func)` |
| `self.frame.animate` | `self.camera.frame.animate` |
| `from manimlib import *` | `from manim import *` |
| `mob.set_backstroke()` | Not available — use `BackgroundRectangle` |
| `mob.fix_in_frame()` | `self.add_fixed_in_frame_mobjects(mob)` |
| `DEG` | `DEGREES` |
| `GlowDot()` | `Dot().set_glow_factor(1)` or just `Dot()` |
| `mob.make_number_changeable()` | `DecimalNumber` with updater |
| `f_always(mob.method, func)` | `mob.add_updater(lambda m: m.method(func()))` |

## Error Recovery

When a render fails, diagnose the error:

- **`LaTeX Error` or `MathTex` compilation failure**: Check for unescaped special characters. Use raw strings (`r"..."`). Escape `%` as `\%` in LaTeX. Ensure `$` is not used (MathTex is already in math mode). **Important**: `\frac{}{}` with nested braces often breaks Manim's LaTeX parser. Use `{numerator \over denominator}` instead of `\frac{numerator}{denominator}` for reliable rendering.
- **`AttributeError: module 'manim' has no attribute`**: You used a ManimGL name. Check the pitfalls table above and `references/manim-api.md`.
- **`TypeError` in animation**: Wrong argument count or type. Check if you passed a mobject where an animation was expected, or vice versa.
- **`ValueError` in Axes**: Check that `x_range`/`y_range` have valid `[min, max, step]` — step must be positive and `max > min`.
- **Import errors**: A needed package isn't installed. Install it and retry.

Fix the error in the scene file using the Edit tool, then re-render. After 2 failed retries, show the full error to the user and ask for guidance.

## Reference Materials

For complex scenes, consult these files for accurate API usage:

- **`references/manim-api.md`** — Comprehensive ManimCE API reference with code snippets for every major class and method. Read this when generating scenes involving Axes, graphing, 3D, or camera movement.
- **`references/patterns.md`** — Common educational animation patterns with skeleton code. Read this for equation derivations, geometric proofs, function plots, and data visualization.
- **`examples/`** — Complete, runnable example scenes. Read these to see correct ManimCE code in context:
  - `01_basic_shapes.py` — Shapes, colors, positioning, VGroup
  - `02_text_and_latex.py` — Text, MathTex, Tex, labels
  - `03_graph_plotting.py` — Axes, plot, ValueTracker, always_redraw
  - `04_transforms.py` — Transform types, equation morphing
  - `05_updaters_dynamic.py` — Dynamic scenes with updaters
  - `06_3d_surface.py` — ThreeDScene, Surface, camera rotation, fixed-in-frame labels
  - `07_multi_object.py` — Programmatic object creation, coordinated multi-object animation
  - `08_annotated_diagram.py` — Arrows, Brace, SurroundingRectangle, flowchart-style layouts

Always prefer reading examples before generating complex scenes. Match the patterns you see there.
