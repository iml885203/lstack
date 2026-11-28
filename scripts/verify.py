#!/usr/bin/env python3
"""Verify the distributable skill package and replay documented examples."""
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")


def links(document):
    for target in LINK.findall(document.read_text()):
        url = urlsplit(target)
        if not url.scheme and not url.netloc and url.path:
            yield (document.parent / unquote(url.path)).resolve()


def check_links(documents):
    for document in documents:
        for target in links(document):
            assert target.exists(), f"{document}: missing {target}"


def verify_package(destination):
    source = ROOT / "skills/lstack"
    installed = destination / "lstack"
    expected = {path.relative_to(source): path.read_bytes()
                for path in source.rglob("*") if path.is_file()}
    actual = {path.relative_to(installed): path.read_bytes()
              for path in installed.rglob("*") if path.is_file()}
    assert actual == expected
    assert installed / "references/core.md" in links(installed / "SKILL.md")
    check_links(installed.rglob("*.md"))


def verify_concurrent_install(root, install):
    for attempt in range(10):
        dest = root / f"concurrent-{attempt}"
        workers = [
            subprocess.Popen(
                [*install, str(dest)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
                text=True,
            )
            for _ in range(12)
        ]
        for worker in workers:
            _, error = worker.communicate(timeout=15)
            if worker.returncode:
                assert worker.returncode == 1 and (
                    "Cannot acquire install lock:" in error or "Existing entry:" in error
                ), error
        assert sum(worker.returncode == 0 for worker in workers) == 1
        assert {entry.name for entry in dest.iterdir()} == {"lstack"}
        verify_package(dest)
    print("PASS 10 rounds of 12 concurrent installs with one complete winner each")


def verify_failed_install(root, install):
    for phase, operation in (("staging", "cp"), ("before-move", "mv"), ("after-move", "mv")):
        dest = root / f"failed-{phase}"
        dest.mkdir()
        marker = dest / "existing-unrelated.txt"
        marker.write_text("preserve me\n")
        tools = root / f"inject-{phase}"
        tools.mkdir()
        wrapper = tools / operation
        real_tool = shutil.which(operation)
        assert real_tool is not None
        wrapper.write_text(
            "#!/bin/sh\n"
            + ('"$LS_FIXTURE_REAL_TOOL" "$@" || exit $?\n' if phase == "after-move" else "")
            + "echo 'Injected failure' >&2\nexit 42\n"
        )
        wrapper.chmod(0o755)
        command = [*install, str(dest)]
        failed = subprocess.run(
            command,
            env={
                **os.environ,
                "PATH": f"{tools}:{os.environ['PATH']}",
                "LS_FIXTURE_REAL_TOOL": real_tool,
            },
            capture_output=True, text=True,
        )
        assert failed.returncode == 42 and "Injected failure" in failed.stderr
        assert {entry.name for entry in dest.iterdir()} == {marker.name}
        assert marker.read_text() == "preserve me\n"
        subprocess.run(command, check=True)
        assert {entry.name for entry in dest.iterdir()} == {marker.name, "lstack"}
        verify_package(dest)
    print("PASS staging and publication failure recovery, preservation and retry")


def verify_install(root):
    install = ["sh", str(ROOT / "scripts" / "install.sh")]
    fresh = root / "fresh install"
    subprocess.run([*install, str(fresh)], check=True)
    assert {entry.name for entry in fresh.iterdir()} == {"lstack"}
    verify_package(fresh)
    repeat = subprocess.run([*install, str(fresh)], capture_output=True, text=True)
    assert repeat.returncode == 1 and "Existing entry:" in repeat.stderr
    verify_package(fresh)

    rejected = root / "rejected-option"
    result = subprocess.run(
        [*install, str(rejected), "--compat"], capture_output=True, text=True
    )
    assert result.returncode == 2 and "Usage:" in result.stderr
    assert not rejected.exists()
    result = subprocess.run(
        [*install, "--compat"], cwd=root, capture_output=True, text=True
    )
    assert result.returncode == 2 and "Usage:" in result.stderr
    assert not (root / "--compat").exists()

    shared = root / "shared"
    shared.mkdir()
    legacy = shared / "orca-po-delivery"
    legacy.mkdir()
    old_policy = legacy / "SKILL.md"
    old_policy.write_text("Fixture old policy\n")
    settings = shared / "settings.json"
    settings.write_text("{\"linked\": \"orca-po-delivery\"}\n")
    settings_before = settings.read_bytes()
    agent = root / "agent"
    agent.mkdir()
    alias = agent / legacy.name
    alias.symlink_to(legacy, target_is_directory=True)

    subprocess.run([*install, str(shared)], check=True)
    verify_package(shared)
    assert {entry.name for entry in shared.iterdir()} == {legacy.name, settings.name, "lstack"}
    assert old_policy.read_text() == "Fixture old policy\n"
    assert alias.readlink() == legacy
    assert (alias / "SKILL.md").read_bytes() == old_policy.read_bytes()
    assert settings.read_bytes() == settings_before
    print("PASS Quick Start, removed option and preservation of existing entry and settings", flush=True)
    subprocess.run([sys.executable, str(ROOT / "examples/check_scenarios.py")], check=True)

    verify_concurrent_install(root, install)
    verify_failed_install(root, install)


def main():
    check_links([
        ROOT / "README.md",
        ROOT / "README.zh-TW.md",
        *ROOT.glob("docs/*.md"),
        ROOT / "examples/README.md",
    ])
    for diagram in (ROOT / "docs").glob("workflow*.svg"):
        ElementTree.parse(diagram)
    with tempfile.TemporaryDirectory(prefix="lstack-verification-") as temporary:
        verify_install(Path(temporary))
    print("PASS README links, SVG markup, installation and scenarios")


if __name__ == "__main__":
    main()
