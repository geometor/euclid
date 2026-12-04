"""Tests for GEOMETOR Euclid canonical structure_map and deterministic assemble module."""

from __future__ import annotations

from pathlib import Path

from geometor.euclid.assemble import (
    EDITION_SLUG,
    assemble_edition,
    default_repo_root,
)

REPO_ROOT = default_repo_root()


def test_assemble_edition_check_is_idempotent_and_audit_ok() -> None:
    """Verify assemble_edition(write=False) passes structural audit with zero container diffs."""
    assert EDITION_SLUG == "heath"
    result = assemble_edition(REPO_ROOT, write=False)

    audit = result["audit"]
    assert isinstance(audit, dict)
    assert audit["ok"] is True
    assert audit["has_structure_map"] is True
    assert audit["total_scans"] == 550
    assert audit["unmapped_scans"] == []
    assert audit["missing_scans"] == []
    assert audit["missing_rst"] == []
    assert audit["stub_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["missing_crops"] == []
    assert audit["missing_svgs"] == []

    vol_audit = result["volumes_audit"]
    assert isinstance(vol_audit, dict)
    assert vol_audit["ok"] is True
    assert vol_audit["total_scans"] == 1438

    assert result["collections_count"] == 4
    assert result["diffs"] == []
    assert result["ok"] is True


def test_structure_map_preserves_three_volume_hierarchy() -> None:
    """Verify resources/heath preserves volume_I, volume_II, and volume_III scan directories."""
    heath_res = REPO_ROOT / "resources" / "heath"
    assert (heath_res / "structure_map.json").is_file()
    for vol in ("volume_I", "volume_II", "volume_III"):
        vol_dir = heath_res / vol
        assert vol_dir.is_dir(), f"Expected volume directory {vol_dir}"
        assert any(vol_dir.rglob("0001.png")), f"Expected native 0001.png inside {vol}"


def test_unified_people_apparatus_only_at_docsrc_root() -> None:
    """Verify people apparatus lives solely at docsrc/people/ with no book-local duplicates."""
    docsrc = REPO_ROOT / "docsrc"
    assert (docsrc / "people" / "index.rst").is_file()
    assert not (docsrc / "data" / "people").exists()
    assert not (docsrc / "heath" / "people").exists()
    person_files = [p for p in (docsrc / "people").glob("*.rst") if p.name != "index.rst"]
    assert len(person_files) >= 195
