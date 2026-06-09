"""Smoke test — ensures the package is importable in CI."""

import voxavatar


def test_package_imports() -> None:
    assert voxavatar is not None


def test_version_is_exposed() -> None:
    assert isinstance(voxavatar.__version__, str)
    assert voxavatar.__version__.count(".") >= 1
