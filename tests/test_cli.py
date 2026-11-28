from pathlib import Path

import pytest
from PIL import Image

from png2svg.cli import build_parser, main


def test_parser_requires_input_and_output() -> None:
    args = build_parser().parse_args(["in.png", "out.svg"])

    assert args.input == "in.png"
    assert args.output == "out.svg"


def test_parser_has_default_radius() -> None:
    args = build_parser().parse_args(["in.png", "out.svg"])

    assert args.radius == 10.0


def test_parser_accepts_custom_radius() -> None:
    args = build_parser().parse_args(["in.png", "out.svg", "--radius", "5"])

    assert args.radius == 5.0


def test_main_converts_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    input_path = tmp_path / "input.png"
    output_path = tmp_path / "output.svg"
    Image.new("RGB", (20, 20), color=(0, 255, 0)).save(input_path)

    monkeypatch.setattr(
        "sys.argv",
        ["png2svg", str(input_path), str(output_path), "--radius", "4"],
    )

    main()

    content = output_path.read_text(encoding="utf-8")
    assert "<svg" in content
    assert "#00ff00" in content


def test_main_requires_arguments(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.argv", ["png2svg"])

    with pytest.raises(SystemExit):
        main()
