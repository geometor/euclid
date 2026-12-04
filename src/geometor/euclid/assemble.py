"""Deterministic folio-layer audit and collection assembly for GEOMETOR Euclid (Heath Edition).

Preserves the native three-volume archival directory hierarchy under
``resources/heath/`` (``volume_I/``, ``volume_II/``, ``volume_III/``, 1,438 scans
across 550 canonical folio stems) while auditing full folio-layer completeness via
``resources/heath/structure_map.json`` and deterministically synchronizing the
declarative Book Codex ``.. collection::`` containers under ``docsrc/heath/``.

Usage::

    python -m geometor.euclid.assemble --check
    python -m geometor.euclid.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    from photon_platform.publish.folio_assemble import (
        assemble_collection_containers,
        audit_edition_structure,
        load_structure_map,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        assemble_collection_containers,
        audit_edition_structure,
        load_structure_map,
    )

__all__ = [
    "EDITION_SLUG",
    "VOLUMES",
    "assemble_edition",
    "audit_three_volume_inventory",
    "default_repo_root",
    "discover_heath_units",
    "main",
]

EDITION_SLUG = "heath"
VOLUMES: tuple[str, ...] = ("volume_I", "volume_II", "volume_III")
_SCAN_NAME_RE = re.compile(r"^\d{4}\.png$")


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/euclid`` repository."""
    return Path(__file__).resolve().parents[3]


def audit_three_volume_inventory(
    edition_dir: Path,
    structure_map: dict[str, object],
) -> dict[str, object]:
    """Verify full three-volume scan parity against ``structure_map.json['volumes']``.

    Args:
        edition_dir: Path to ``resources/heath``.
        structure_map: Parsed JSON dictionary from ``resources/heath/structure_map.json``.

    Returns:
        Dictionary reporting per-volume scan counts, missing or unmapped paths, and ``ok`` flag.
    """
    raw_volumes = structure_map.get("volumes")
    mapped_volumes = raw_volumes if isinstance(raw_volumes, dict) else {}

    per_volume: dict[str, dict[str, int]] = {}
    unmapped: list[str] = []
    missing: list[str] = []
    total_scans = 0

    for vol in VOLUMES:
        vdir = edition_dir / vol
        disk_map: dict[str, str] = {}
        if vdir.is_dir():
            for png in sorted(vdir.rglob("[0-9][0-9][0-9][0-9].png")):
                if _SCAN_NAME_RE.match(png.name):
                    disk_map[png.stem] = png.relative_to(edition_dir).as_posix()
        total_scans += len(disk_map)

        raw_vol = mapped_volumes.get(vol)
        vol_map = raw_vol if isinstance(raw_vol, dict) else {}

        vol_unmapped = [f"{vol}:{fid}" for fid in sorted(disk_map) if fid not in vol_map]
        vol_missing = [f"{vol}:{fid}" for fid in sorted(vol_map) if fid not in disk_map]
        unmapped.extend(vol_unmapped)
        missing.extend(vol_missing)
        per_volume[vol] = {
            "disk_scans": len(disk_map),
            "mapped_scans": len(vol_map),
            "unmapped": len(vol_unmapped),
            "missing": len(vol_missing),
        }

    return {
        "total_scans": total_scans,
        "volumes": per_volume,
        "unmapped": unmapped,
        "missing": missing,
        "ok": total_scans > 0 and not unmapped and not missing,
    }


def discover_heath_units(book_dir: Path) -> list[dict[str, object]]:
    """Return ordered compiled unit records under ``docsrc/heath/``.

    Args:
        book_dir: Path to ``docsrc/heath``.

    Returns:
        List of unit dictionaries recording relative path and presence of ``summary.rst``.
    """
    units: list[dict[str, object]] = []
    if not book_dir.is_dir():
        return units
    for idx_path in sorted(book_dir.rglob("index.rst")):
        rel = idx_path.parent.relative_to(book_dir).as_posix()
        units.append(
            {
                "unit": "." if rel == "." else rel,
                "has_summary": (idx_path.parent / "summary.rst").is_file(),
                "has_commentary": (idx_path.parent / "commentary.rst").is_file(),
            }
        )
    return units


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    notes_only: bool = False,
) -> dict[str, object]:
    """Audit ``resources/heath/`` and sync declarative Book Codex containers.

    Args:
        repo_root: Repository root path (defaults to the ``geometor/euclid`` root).
        write: When ``True``, write updated collection container pages to disk; when
            ``False``, run in check mode and report any container or inventory drift.
        notes_only: Accepted for ``publish assemble --notes-only`` compatibility.

    Returns:
        Structured JSON-safe summary dictionary consumed by ``publish assemble``.
    """
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root is not None
        else default_repo_root()
    )
    edition_dir = root / "resources" / EDITION_SLUG
    book_dir = root / "docsrc" / EDITION_SLUG

    smap = load_structure_map(edition_dir)
    audit = audit_edition_structure(edition_dir)
    volumes_audit = audit_three_volume_inventory(edition_dir, smap)
    units = discover_heath_units(book_dir)

    diffs: list[str] = []
    collections: list[dict[str, object]] = []
    if not notes_only:
        collections = assemble_collection_containers(edition_dir, book_dir, write=write)
        if not write:
            for item in collections:
                if item.get("changed"):
                    diffs.append(f"collection_drift:{item['path']}")

    if not volumes_audit.get("ok"):
        unmapped_vols = volumes_audit.get("unmapped")
        missing_vols = volumes_audit.get("missing")
        if isinstance(unmapped_vols, list):
            diffs.extend(f"volume_unmapped:{x}" for x in unmapped_vols)
        if isinstance(missing_vols, list):
            diffs.extend(f"volume_missing:{x}" for x in missing_vols)

    missing_summaries = [
        str(u["unit"]) for u in units if not bool(u.get("has_summary"))
    ]
    if missing_summaries:
        diffs.extend(f"missing_summary:{u}" for u in missing_summaries)

    ok = bool(audit.get("ok")) and bool(volumes_audit.get("ok")) and not diffs
    return {
        "edition": EDITION_SLUG,
        "mode": "assembled" if write else "check",
        "audit": audit,
        "volumes_audit": volumes_audit,
        "collections": collections,
        "collections_count": len(collections),
        "units": units,
        "diffs": diffs,
        "ok": ok,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for ``python -m geometor.euclid.assemble``.

    Args:
        argv: Optional command-line argument list.

    Returns:
        Zero exit code on success, non-zero on audit or drift failure.
    """
    parser = argparse.ArgumentParser(
        description="Audit resources/heath/ and assemble GEOMETOR Euclid containers."
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=default_repo_root(),
        help="Path to the geometor/euclid repository root.",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify deterministic parity without modifying files.",
    )
    parser.add_argument(
        "--notes-only",
        action="store_true",
        help="Run structural audit without rewriting container files.",
    )
    args = parser.parse_args(argv)
    report = assemble_edition(args.repo, write=not args.check, notes_only=args.notes_only)
    summary = {k: v for k, v in report.items() if k != "units"}
    summary["units_count"] = len(report["units"]) if isinstance(report["units"], list) else 0
    print(json.dumps(summary, indent=2))
    return 0 if bool(report.get("ok")) else 1


if __name__ == "__main__":
    raise SystemExit(main())
