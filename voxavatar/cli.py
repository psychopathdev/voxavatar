"""voxavatar command-line interface."""

from __future__ import annotations

import argparse
import sys

from voxavatar.audio.wav import write_wav
from voxavatar.phonemes.g2p import g2p
from voxavatar.providers.registry import get, list_providers
from voxavatar.visemes.timeline import build_from_phonemes


def _read_text(text: str) -> str:
    """Return ``text``, or stdin contents when ``text`` is ``-``."""
    if text == "-":
        return sys.stdin.read().strip()
    return text


def _cmd_say(args: argparse.Namespace) -> int:
    tts = get("sine_tts")()
    spoken = _read_text(args.text)
    buf = tts.synthesize(spoken)
    write_wav(args.out, buf)
    if not args.quiet:
        print(f"wrote {buf.duration_s:.2f}s of audio to {args.out}")
    if args.visemes:
        timeline = build_from_phonemes(g2p(spoken))
        with open(args.visemes, "w") as fp:
            fp.write(timeline.to_json())
        if not args.quiet:
            print(f"wrote {len(timeline.visemes)} visemes to {args.visemes}")
    return 0


def _cmd_providers(args: argparse.Namespace) -> int:
    del args
    for name in list_providers():
        print(name)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="voxavatar")
    parser.add_argument("-q", "--quiet", action="store_true", help="suppress status output")
    sub = parser.add_subparsers(dest="command", required=True)

    say = sub.add_parser("say", help="synthesize a WAV from text")
    say.add_argument("text")
    say.add_argument("-o", "--out", default="out.wav")
    say.add_argument("--visemes", help="also write a viseme timeline JSON here")
    say.set_defaults(func=_cmd_say)

    providers = sub.add_parser("providers", help="list registered providers")
    providers.set_defaults(func=_cmd_providers)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    func = args.func
    return int(func(args))
