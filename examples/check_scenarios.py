#!/usr/bin/env python3
"""Disposable delivery replays. The decision functions are fixture assertions."""
from pathlib import Path
import subprocess
import tempfile


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True).strip()


def commit(repo, content, message):
    (repo / "greeting.txt").write_text(content)
    git(repo, "add", "greeting.txt")
    git(repo, "commit", "-qm", message)
    return git(repo, "rev-parse", "HEAD")


def observe(repo, candidate):
    return git(repo, "show", f"{candidate}:greeting.txt")


def decision(action, allowed, candidate, ci, acceptance, review_required=False, review=None):
    if action not in allowed:
        return "unauthorized"
    if ci is False or acceptance.get(candidate) is False:
        return "blocked"
    if ci is not True or acceptance.get(candidate) is not True:
        return "pending"
    if review_required and review != candidate:
        return "pending"
    return "ready"


def replay(root):
    repo = root / "project"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.name", "Fixture")
    git(repo, "config", "user.email", "fixture@example.invalid")
    git(repo, "config", "core.hooksPath", "/dev/null")
    (repo / "request.txt").write_text("world")
    git(repo, "add", "request.txt")
    commit(repo, "hello", "base")

    # Homelab-style maintenance. Repository allows a direct fast-forward.
    git(repo, "switch", "-qc", "maintenance")
    small = commit(repo, "hello local", "adjust fixture label")
    evidence = {small: observe(repo, small) == "hello local"}
    assert decision("integrate", {"integrate"}, small, True, evidence) == "ready"
    git(repo, "switch", "-q", "main")
    git(repo, "merge", "-q", "--ff-only", small)
    assert git(repo, "rev-parse", "main") == small
    assert observe(repo, "main") == "hello local"
    print("PASS direct main integration with focused acceptance and no PR")

    # PR-style bug fix. Fixture CI confirms the file exists, while the
    # original caller expects exact text. The PR is represented by base/head.
    git(repo, "switch", "-qc", "bugfix")
    broken = commit(repo, "hello broken", "insufficient fix")
    checks_green = bool(observe(repo, broken))
    evidence = {broken: observe(repo, broken) == "hello world"}
    assert checks_green
    assert decision("merge", {"merge"}, broken, checks_green, evidence) == "blocked"
    fixed = commit(repo, "hello world", "fix original caller")
    assert decision("merge", {"merge"}, fixed, True, evidence) == "pending"
    # The latest commit changed the greeting but kept the input fixture.
    # Carry forward the fixture only after comparing its blob identity.
    assert git(repo, "rev-parse", f"{broken}:request.txt") == git(
        repo, "rev-parse", f"{fixed}:request.txt"
    )
    evidence[fixed] = observe(repo, fixed) == "hello world"
    pr = {"base": git(repo, "rev-parse", "main"), "head": fixed}
    assert decision("pr", {"pr"}, fixed, True, evidence) == "ready"
    assert decision("merge", {"pr"}, fixed, True, evidence) == "unauthorized"
    assert decision("deploy", {"pr"}, fixed, True, evidence) == "unauthorized"
    assert pr == {"base": small, "head": fixed}
    print("PASS green CI blocks failing original scenario, new head needs replay, PR-only stops at PR")

    # Formal feature release. A separate evidence record represents an
    # independent reviewer. The test environment is a disposable directory.
    git(repo, "switch", "-qc", "feature", "main")
    feature = commit(repo, "hello staging", "add staging greeting")
    evidence = {feature: observe(repo, feature) == "hello staging"}
    scores = (4, 4, 4, 4, 4, 4)
    readiness = min(scores) >= 3 and sum(scores) >= 4 * len(scores)
    assert decision("deploy", {"deploy"}, feature, True, evidence, True, fixed) == "pending"
    assert readiness and decision("deploy", {"deploy"}, feature, True, evidence, True, feature) == "ready"
    environment = root / "staging"
    environment.mkdir()
    (environment / "revision").write_text(feature)
    (environment / "greeting.txt").write_text(observe(repo, feature))
    assert (environment / "revision").read_text() == feature
    assert (environment / "greeting.txt").read_text() == "hello staging"
    print("PASS formal feature release to fixture staging with current review and post-release replay")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="lstack-scenarios-") as directory:
        replay(Path(directory))
