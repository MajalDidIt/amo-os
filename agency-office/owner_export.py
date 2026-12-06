"""Explicit, local Owner source export. No ledger, credentials or runtime files."""
import argparse
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path, PurePosixPath

SOURCE_LIST = "owner_export_sources.txt"
FINDER_LAUNCHER = "Run Amo Command Center.command"
MAX_FILE = 8 * 1024 * 1024
MAX_TOTAL = 32 * 1024 * 1024
SIGNATURES = (
    ("private key", re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----")),
    ("provider token", re.compile(rb"\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[0-9A-Za-z_-]{30,}|AKIA[0-9A-Z]{16})\b")),
    ("credential assignment", re.compile(rb"(?i)\b(?:api[_-]?key|secret|token|password)\s*[=:]\s*['\"]?[A-Za-z0-9_+/=.-]{24,}")),
)


def _approved_paths(root):
    listing = root / SOURCE_LIST
    if listing.is_symlink() or not listing.is_file():
        raise ValueError("Owner source allowlist is missing or unsafe")
    names = [line.strip() for line in listing.read_text(encoding="utf-8").splitlines()
             if line.strip() and not line.lstrip().startswith("#")]
    if not names or len(set(names)) != len(names):
        raise ValueError("Owner source allowlist is empty or has duplicates")
    names.append(SOURCE_LIST)
    for name in names:
        path = PurePosixPath(name)
        if (path.is_absolute() or any(piece in ("", ".", "..") or piece.startswith(".") for piece in path.parts)
                or "\\" in name or str(path) != name or name == "export-manifest.json"):
            raise ValueError("Owner source allowlist contains an unsafe path")
        if (path.parts[0] in {"runtime", "data", "output", "backups", "logs", "node_modules"}
                or path.suffix.lower() in {".env", ".sqlite", ".db", ".pem", ".key", ".p12", ".pfx"}
                or path.name.lower() in {"id_rsa", "id_ed25519"}):
            raise ValueError("Owner source allowlist contains a prohibited private-data path")
    return sorted(names)


def _source_bytes(root, names):
    files = {}
    total = 0
    for name in names:
        relative = PurePosixPath(name)
        current = root
        for piece in relative.parts:
            current = current / piece
            if current.is_symlink():
                raise ValueError("Owner source allowlist points through a symlink: " + name)
        if not current.is_file():
            raise ValueError("Approved source is missing or not a regular file: " + name)
        if current.stat().st_size > MAX_FILE:
            raise ValueError("Approved source exceeds the export size limit: " + name)
        content = current.read_bytes()
        total += len(content)
        if total > MAX_TOTAL:
            raise ValueError("Owner source export exceeds the total size limit")
        for label, signature in SIGNATURES:
            if signature.search(content):
                raise ValueError("Credential-like content (" + label + ") in approved source: " + name)
        files[name] = content
    return files


def _add(archive, name, content):
    entry = zipfile.ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
    entry.compress_type = zipfile.ZIP_DEFLATED
    entry.create_system = 3
    entry.external_attr = (0o755 if name == FINDER_LAUNCHER else 0o644) << 16
    archive.writestr(entry, content)


def export_sources(root, output):
    root = Path(root).resolve()
    requested_output = Path(output).absolute()
    output = requested_output.parent.resolve() / requested_output.name
    if not root.is_dir():
        raise ValueError("Owner source root is unavailable")
    if output.exists():
        raise FileExistsError("Owner export destination already exists")
    if root == output or root in output.parents:
        raise ValueError("Owner export must be written outside the source tree")
    if not output.parent.is_dir():
        raise ValueError("Owner export destination directory is unavailable")
    files = _source_bytes(root, _approved_paths(root))
    manifest = {"format": "amo-owner-source-export/v1",
                "scan": "Local signatures only; absence of a match is not proof that no secret exists.",
                "files": {name: hashlib.sha256(content).hexdigest() for name, content in files.items()}}
    with output.open("xb") as stream:
        try:
            with zipfile.ZipFile(stream, "w") as archive:
                for name, content in files.items():
                    _add(archive, name, content)
                _add(archive, "export-manifest.json", json.dumps(manifest, sort_keys=True, indent=2).encode() + b"\n")
        except Exception:
            output.unlink(missing_ok=True)
            raise
    return manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description="Export approved Amo Office source files locally after a credential-signature check.")
    parser.add_argument("--output", type=Path, required=True, help="New ZIP path outside the source tree; never overwritten")
    args = parser.parse_args(argv)
    try:
        manifest = export_sources(Path(__file__).resolve().parent, args.output)
    except (OSError, ValueError) as error:
        print("Owner export refused: " + str(error), file=sys.stderr)
        return 1
    print("Owner export written: " + str(args.output) + " (" + str(len(manifest["files"])) + " approved files; review before sharing)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
