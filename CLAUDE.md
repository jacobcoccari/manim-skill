# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This repository is the development workspace for the `/animate` Claude Code skill — a skill that translates natural language descriptions into ManimCE (Community Edition) animations. The skill generates complete Python scene files, renders them via the `manim` CLI, and returns the output.

## Repository Structure

- `skill/` — The skill definition and supporting files (mirrored to `~/.claude/skills/animate/`)
  - `SKILL.md` — Main skill definition with YAML frontmatter
  - `references/manim-api.md` — ManimCE API reference
  - `references/patterns.md` — Educational animation patterns
  - `examples/` — 5 complete, runnable ManimCE scene files

## Deploying Skill Changes

After editing files in `skill/`, copy them to the active skill directory:

```bash
cp -r skill/* ~/.claude/skills/animate/
```

## ManimCE vs ManimGL

This skill exclusively targets **ManimCE** (`pip install manim`, `from manim import *`). Never use ManimGL (`manimlib`) patterns:

- `Create(mob)` not `ShowCreation(mob)`
- `Tex(r"text")` not `TexText("text")`
- `axes.plot(func)` not `axes.get_graph(func)`
- `self.camera.frame.animate` not `self.frame.animate`
- `DEGREES` not `DEG`
- `self.add_fixed_in_frame_mobjects(mob)` not `mob.fix_in_frame()`

## ManimCE Documentation

- Official docs: https://docs.manim.community/
- API reference: https://docs.manim.community/en/stable/reference.html
- Examples gallery: https://docs.manim.community/en/stable/examples.html

## Testing the Skill

1. Ensure ManimCE is installed: `pip install manim`
2. Ensure system deps: `brew install cairo pango ffmpeg` (macOS)
3. Copy skill files: `cp -r skill/* ~/.claude/skills/animate/`
4. In any directory, run `/animate a blue circle morphing into a red square`
5. Check `./manim_output/` for the generated `.py` file and rendered video in `./manim_output/media/`

## Testing Examples Directly

```bash
cd skill/examples
manim render -ql 01_basic_shapes.py BasicShapes
manim render -ql 02_text_and_latex.py TextAndLatex
manim render -ql 03_graph_plotting.py GraphPlotting
manim render -ql 04_transforms.py TransformExamples
manim render -ql 05_updaters_dynamic.py UpdatersDynamic
```
