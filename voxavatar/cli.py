"""voxavatar command-line interface."""

from __future__ import annotations

import argparse
import sys

from voxavatar.audio.wav import write_wav
from voxavatar.providers.registry import get


def _cmd_say(args: argparse.Namespace) -> int:
    tts = get("sine_tts")()
    buf = tts.synthesize(args.text)
    write_wav(args.out, buf)
    print(f"wrote {buf.duration_s:.2f}s of audio to {args.out}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="voxavatar")
    sub = parser.add_subparsers(dest="command", required=True)

    say = sub.add_parser("say", help="synthesize a WAV from text")
    say.add_argument("text")
    say.add_argument("-o", "--out", default="out.wav")
    say.set_defaults(func=_cmd_say)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    func = args.func
    return int(func(args))
