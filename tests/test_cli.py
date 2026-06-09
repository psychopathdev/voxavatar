"""Tests for the CLI."""

from __future__ import annotations

from pathlib import Path

from voxavatar.cli import main


def test_providers_lists_defaults(capsys) -> None:  # type: ignore[no-untyped-def]
    rc = main(["providers"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "echo_llm" in out
    assert "sine_tts" in out


def test_say_writes_wav(tmp_path: Path) -> None:
    out = tmp_path / "hi.wav"
    rc = main(["-q", "say", "hello there", "-o", str(out)])
    assert rc == 0
    assert out.exists()
    assert out.stat().st_size > 0


def test_say_writes_visemes(tmp_path: Path) -> None:
    out = tmp_path / "hi.wav"
    vis = tmp_path / "hi.json"
    main(["-q", "say", "hello", "-o", str(out), "--visemes", str(vis)])
    assert vis.exists()
    assert vis.read_text().startswith("{")
