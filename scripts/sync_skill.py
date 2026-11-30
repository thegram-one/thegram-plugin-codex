#!/usr/bin/env python3
"""Copy the shared skill from a committed thegram-vault checkout and pin the commit it was read at."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from package_plugin import PackageError, SKILL_ROOT, SKILL_SOURCE_PATH, SKILL_SOURCE_REPOSITORY, json_bytes, local_tree, read_local_file, shared_skill_hashes, validate_skill_files, verify_shared_skill


def git(source: Path, *args: str) -> str:
    done = subprocess.run(["git", "-C", str(source), *args], capture_output=True, text=True)
    if done.returncode:
        raise PackageError(f"git {' '.join(args)} failed in {source}: {done.stderr.strip()}")
    return done.stdout.strip()


def sync(source: Path, root: Path) -> dict:
    data = read_local_file(source / SKILL_SOURCE_PATH)
    if git(source, "status", "--porcelain", "--", SKILL_SOURCE_PATH):
        raise PackageError("The shared skill in the thegram-vault checkout is not committed; commit it first")
    commit = git(source, "rev-parse", "HEAD")
    skill = SKILL_ROOT + "/SKILL.md"
    validate_skill_files({skill: data}, [SKILL_ROOT])
    existing = local_tree(root, SKILL_ROOT)
    for name in existing.keys() - {skill}:
        (root / name).unlink()
    (root / skill).write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    lock = {
        "source": {"repository": SKILL_SOURCE_REPOSITORY, "path": SKILL_SOURCE_PATH, "commit": commit, "sha256": digest},
        "files": shared_skill_hashes({skill: data}, SKILL_ROOT),
    }
    (root / "skill-source.lock.json").write_bytes(json_bytes(lock))
    verify_shared_skill(root)
    return lock


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--source", type=Path, help="A thegram-vault checkout whose thegram-cloud skill is committed")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        if args.check:
            verify_shared_skill(args.root)
            print("Shared workflow matches the pinned thegram-vault copy")
        elif args.source:
            lock = sync(args.source, args.root)
            print(json.dumps(lock, ensure_ascii=False, indent=2))
        else:
            parser.error("--source or --check is required")
    except (PackageError, OSError, json.JSONDecodeError) as error:
        parser.exit(1, f"Shared skill sync failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
