"""Smoke test — ensures the package is importable in CI."""

import voxavatar


def test_package_imports() -> None:
    assert voxavatar is not None
