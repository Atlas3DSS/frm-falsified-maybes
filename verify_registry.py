#!/usr/bin/env python3
"""Pure-stdlib verifier for the thin links-only frm-falsified-maybes registry.

Validates Apache-2.0 license integrity, flat repository structure, machine
registry schema invariants, top-page summary word budgets, accidental local
metadata leaks, and SHA-256 checksum parity across tracked repository files.
"""
from __future__ import annotations

import getpass
import hashlib
import json
import os
import pathlib
import re
import socket
import types
from typing import Any, Dict, Iterable, List, Tuple

ROOT = pathlib.Path(__file__).resolve().parent
APACHE2_SHA256 = (
    "d8828ca49a3521849730f67aba7d5db3"
    "597fa46be204c1f5f3b3d6ae8e3140ac"
)

GENERIC_LEAK_PATTERNS: Tuple[Tuple[str, re.Pattern[str]], ...] = (
    (
        "abs_home_or_mount",
        re.compile(r"/(?:home|Users|mnt|root)/[A-Za-z0-9._-]+"),
    ),
    (
        "win_user_path",
        re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+"),
    ),
    (
        "rfc1918_ip",
        re.compile(
            r"\b(?:10\.\d{1,3}|192\.168|"
            r"172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b"
        ),
    ),
    (
        "internal_gpu_job_id",
        re.compile(r"\bgpu-\d{8}T\d{6}Z-[0-9a-f]{8}\b"),
    ),
    (
        "internal_attest_id",
        re.compile(r"\batt-[0-9a-f]{8}\b"),
    ),
    (
        "vault_prefix_rule",
        re.compile(r"\bblind[-_][a-z0-9_-]+\b", re.IGNORECASE),
    ),
    (
        "vault_suffix_rule",
        re.compile(
            r"\b[a-z0-9]+_blind(?:_[a-z0-9]+)?\b", re.IGNORECASE
        ),
    ),
)


def sha256_file(path: pathlib.Path) -> str:
    """Compute the lowercase hexadecimal SHA-256 digest of a file.

    Args:
        path: Filesystem path to the file to hash.

    Returns:
        Hexadecimal SHA-256 digest string.

    Raises:
        OSError: If ``path`` cannot be read.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def runtime_identity_tokens() -> List[str]:
    """Collect non-generic local user and host identity tokens for leak scans.

    Inspects the active process user, hostname, standard identity environment
    variables, and home directory basename, excluding common generic names.

    Returns:
        Sorted list of identity token strings of length at least four.
    """
    raw = set()
    for getter in (getpass.getuser, socket.gethostname):
        try:
            val = getter()
            if val and len(val) >= 4:
                raw.add(val)
        except Exception:
            pass
    for key in ("USER", "LOGNAME", "HOSTNAME"):
        val = os.environ.get(key, "").strip()
        if val and len(val) >= 4:
            raw.add(val)
    try:
        home_name = pathlib.Path.home().name
        if home_name and len(home_name) >= 4:
            raw.add(home_name)
    except Exception:
        pass
    skip = {
        "root",
        "user",
        "admin",
        "runner",
        "ubuntu",
        "linux",
        "localhost",
        "build",
        "test",
    }
    return sorted(tok for tok in raw if tok.lower() not in skip)


def _walk_consts(code_obj: types.CodeType) -> Iterable[str]:
    """Yield string constants recursively from a compiled Python code object.

    Args:
        code_obj: Compiled Python ``CodeType`` object to inspect.

    Yields:
        String literals and latin-1 decoded byte literals embedded in
        ``code_obj`` and any nested code objects.
    """
    for const in code_obj.co_consts:
        if isinstance(const, types.CodeType):
            yield from _walk_consts(const)
        elif isinstance(const, str):
            yield const
        elif isinstance(const, bytes):
            yield const.decode("latin-1", errors="replace")
        elif isinstance(const, (tuple, frozenset)):
            for item in const:
                if isinstance(item, types.CodeType):
                    yield from _walk_consts(item)
                elif isinstance(item, str):
                    yield item


def count_four_word_metrics(text: str) -> Dict[str, int]:
    """Count words in Markdown text under four conservative tokenizers.

    Args:
        text: Input Markdown text to measure.

    Returns:
        Mapping with ``whitespace``, ``md_stripped``, ``regex_words``, and
        ``hyphen_split`` integer word counts.
    """
    c_ws = len(text.split())
    stripped = re.sub(r"\[([^\]]+)\]\([^\)]+\)", r"\1", text)
    stripped = re.sub(r"[#*_`>|~]", " ", stripped)
    hyphen_tokens = [
        tok
        for word in stripped.split()
        for tok in re.split(r"[-–—/]+", word)
        if re.search(r"[A-Za-z0-9]", tok)
    ]
    return {
        "whitespace": c_ws,
        "md_stripped": len(stripped.split()),
        "regex_words": len(re.findall(r"\b\w+\b", stripped)),
        "hyphen_split": len(hyphen_tokens),
    }


def scan_leaks(root: pathlib.Path = ROOT) -> Dict[str, List[str]]:
    """Scan repository files and compiled Python constants for leaked tokens.

    Args:
        root: Repository root directory to scan.

    Returns:
        Mapping from relative POSIX file path to list of matched leak labels
        and truncated match snippets; empty dict when clean.

    Raises:
        OSError: If a scanned file cannot be read.
        UnicodeDecodeError: If a scanned file is not valid UTF-8.
        SyntaxError: If a scanned Python file fails to compile.
    """
    id_pats = [
        (
            f"id_{idx}",
            re.compile(r"\b" + re.escape(tok) + r"\b", re.IGNORECASE),
        )
        for idx, tok in enumerate(runtime_identity_tokens())
    ]
    all_pats = (*GENERIC_LEAK_PATTERNS, *id_pats)
    hits: Dict[str, List[str]] = {}
    for path in sorted(root.rglob("*")):
        if (
            not path.is_file()
            or ".git" in path.parts
            or "__pycache__" in path.parts
        ):
            continue
        rel = str(path.relative_to(root))
        txt = path.read_text(encoding="utf-8")
        found: List[str] = []
        for lbl, pat in all_pats:
            match = pat.search(txt)
            if match:
                found.append(f"{lbl}:{match.group(0)[:48]}")
        if path.suffix == ".py":
            code = compile(txt, rel, "exec")
            for const_str in _walk_consts(code):
                for lbl, pat in all_pats:
                    match = pat.search(const_str)
                    if match:
                        snippet = match.group(0)[:48]
                        found.append(f"co_consts:{lbl}:{snippet}")
        if found:
            hits[rel] = found
    return hits


def verify_sha256sums(root: pathlib.Path = ROOT) -> Dict[str, Any]:
    """Verify SHA256SUMS.txt coverage and digest parity for repository files.

    Args:
        root: Repository root directory containing ``SHA256SUMS.txt``.

    Returns:
        Dictionary reporting ``passed``, ``count``, ``missing``, ``extra``,
        and ``mismatched`` entries (or ``error`` if ``SHA256SUMS.txt`` is
        absent).

    Raises:
        ValueError: If a non-empty line in ``SHA256SUMS.txt`` lacks the
            standard two-space digest separator.
    """
    sums = root / "SHA256SUMS.txt"
    if not sums.is_file():
        return {"passed": False, "error": "Missing SHA256SUMS.txt"}
    listed: Dict[str, str] = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, rel = line.split("  ", 1)
            listed[rel] = digest
    expected = {
        str(path.relative_to(root))
        for path in sorted(root.rglob("*"))
        if (
            path.is_file()
            and ".git" not in path.parts
            and "__pycache__" not in path.parts
            and path.name != "SHA256SUMS.txt"
        )
    }
    missing = sorted(expected - set(listed))
    extra = sorted(set(listed) - expected)
    bad = [
        rel
        for rel, digest in sorted(listed.items())
        if not (root / rel).is_file() or sha256_file(root / rel) != digest
    ]
    return {
        "passed": not missing and not extra and not bad,
        "count": len(listed),
        "missing": missing,
        "extra": extra,
        "mismatched": bad,
    }


def verify_all(root: pathlib.Path = ROOT) -> Dict[str, Any]:
    """Run all structural, schema, leak, word-budget, and checksum checks.

    Args:
        root: Repository root directory to verify.

    Returns:
        Structured report dictionary containing ``passed`` and per-check
        diagnostic fields, with ``certifies_zero_unknowns`` fixed to ``False``.

    Raises:
        OSError: If required registry files are missing or unreadable.
        json.JSONDecodeError: If ``REGISTRY.json`` contains invalid JSON.
    """
    lic_path = root / "LICENSE"
    lic_ok = lic_path.is_file() and sha256_file(lic_path) == APACHE2_SHA256
    subdirs = [
        path.name
        for path in root.iterdir()
        if path.is_dir() and path.name != ".git"
    ]
    reg = json.loads((root / "REGISTRY.json").read_text(encoding="utf-8"))
    ids = [entry["id"] for entry in reg.get("entries", [])]
    expected_ids = ["PRIOR_P01", "FM-01", "FM-02", "FM-03", "FM-04"]
    ids_ok = (
        ids == expected_ids
        and reg.get("certifies_zero_unknowns") is False
    )
    top_text = (root / "TOP_PAGE_SUMMARY.md").read_text(encoding="utf-8")
    top_counts = count_four_word_metrics(top_text)
    leaks = scan_leaks(root)
    sums = verify_sha256sums(root)
    passed = (
        lic_ok
        and not subdirs
        and ids_ok
        and all(val <= 400 for val in top_counts.values())
        and not leaks
        and sums["passed"]
    )
    return {
        "passed": passed,
        "license_apache2_ok": lic_ok,
        "unexpected_subdirs": subdirs,
        "registry_ids_ok": ids_ok,
        "top_page_word_counts": top_counts,
        "leaks": leaks,
        "sha256sums": sums,
        "certifies_zero_unknowns": False,
    }


def main() -> int:
    """Execute full repository verification and print the JSON report.

    Returns:
        Process exit code: ``0`` when all checks pass, ``1`` otherwise.
    """
    res = verify_all(ROOT)
    print(json.dumps(res, indent=2, sort_keys=True))
    return 0 if res["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
