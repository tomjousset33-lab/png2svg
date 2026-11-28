# 
Convert a low-resolution PNG picture into a scalable SVG "wallpaper" made of
colored hexagons, sampled from the original image.

(https://github.com/tomjousset33-lab/png2svg)

How it works :

The input image is covered with a grid of hexagons. For each hexagon, a few
pixels around its center are sampled and averaged into a single color. The
hexagon is then drawn in the output SVG with that color, producing a
scalable, hexagonal mosaic version of the original picture.


PNG image --> hexagon grid --> color sampling --> SVG hexagons --> SVG file


Installation

git clone https://github.com/tomjousset33-lab/png2svg
cd png2svg
uv sync

Usage

Command line

```bash
uv run png2svg INPUT.png OUTPUT.svg --radius 10
```

Example:

```bash
uv run png2svg "C:\path\to\my picture.png" wallpaper.svg --radius 8
```

Development

Run the test suite, linter, formatter and type checker:

uv run pytest --cov=src --cov-report=term-missing
uv run ruff check .
uv run ruff format --check .
uv run mypy src


These same checks run automatically on every push and pull request via
GitHub Actions (see `.github/workflows/tests.yml`).


