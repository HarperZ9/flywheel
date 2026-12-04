"""Tests for Universal Anne Harrington Tri-Channel Reconstruction (`harrington-tri-channel/1`)."""
from __future__ import annotations

import shutil
import struct
import subprocess
from pathlib import Path

from gather.deconstruct import (
    HARRINGTON_SCHEMA,
    deconstruct_artifact,
    harrington_reconstruct_workflow,
    media_to_distill_workflow,
)
from gather.engine_receipt import verify_gather_engine_receipt


def _write_tiny_png(path: Path) -> Path:
    # Minimal valid 16x12 8-bit RGB PNG header sufficient for probe_image_header
    ihdr = struct.pack(">IIBBBBB", 16, 12, 8, 2, 0, 0, 0)
    raw = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + ihdr + b"\x00\x00\x00\x00"
    path.write_bytes(raw)
    return path


def _write_sidecar(path: Path) -> Path:
    body = (
        "---\n"
        'format: "daylight.sidecar/1"\n'
        'source_site: "x"\n'
        "---\n\n"
        "# Agentic Video Reconstruction\n\n"
        "> Combining exhaustive spatial zone text, ground-truth anchor frames, and executable code "
        "recovers fine physical motion across 3 iterative rounds.\n"
        "> Code at https://github.com/HarperZ9/buildlang and paper https://arxiv.org/abs/2604.18572.\n"
    )
    path.write_text(body, encoding="utf-8")
    return path


def test_harrington_workflow_on_image_and_buildc_sketch(tmp_path: Path) -> None:
    img = _write_tiny_png(tmp_path / "sample_frame.png")
    out_dir = tmp_path / "recon_img"
    res = harrington_reconstruct_workflow(img, out_dir, rounds=3)
    assert res["workflow"] == "harrington_reconstruct"
    assert res["schema"] == HARRINGTON_SCHEMA
    bundle = res["bundle"]
    ch1 = bundle["channel_1_zone_and_negative_spec"]
    ch2 = bundle["channel_2_ground_truth_anchor"]
    ledger = bundle["refinement_ledger"]

    assert ch1["measured_counts"]["width"] == 16
    assert ch1["measured_counts"]["height"] == 12
    assert len(ch1["negative_invariants"]) >= 3
    assert ch2["anchor_token"] == "<ANCHOR_REF_0>"
    assert ch2["source_sha256"].startswith("sha256:")
    assert ledger["vacuously_true"] is False
    assert ledger["domain_cardinality"] == 16
    assert ledger["selected_round"] == 3
    assert ledger["round_history"][2]["residual_loss"] < ledger["round_history"][0]["residual_loss"]
    assert ledger["clean_room_surpass_ready"] is True

    bld_path = out_dir / "executable_sketch.bld"
    assert bld_path.is_file()
    buildc = shutil.which("buildc")
    if buildc:
        chk = subprocess.run([buildc, "check", str(bld_path)], capture_output=True, text=True, timeout=20)
        assert chk.returncode == 0, chk.stderr

    ok, errs = verify_gather_engine_receipt(res["receipt"], check_files=True)
    assert ok is True, errs


def test_harrington_attached_to_sidecar_distill_and_auto(tmp_path: Path) -> None:
    sc = _write_sidecar(tmp_path / "harrington_post.md")
    distill_res = media_to_distill_workflow(sc, tmp_path / "distill_out")
    tri = distill_res["handoff"]["harrington_tri_channel"]
    assert tri["schema"] == HARRINGTON_SCHEMA
    assert tri["channel_1_zone_and_negative_spec"]["measured_counts"]["arxiv_count"] == 1
    assert tri["channel_1_zone_and_negative_spec"]["measured_counts"]["repo_count"] == 1
    assert tri["refinement_ledger"]["vacuously_true"] is False

    auto_res = deconstruct_artifact(sc, out_dir=tmp_path / "auto_out")
    assert auto_res["harrington_tri_channel"]["schema"] == HARRINGTON_SCHEMA
