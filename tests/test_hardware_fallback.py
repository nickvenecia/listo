"""A hardware encoder that won't start (a Mac's H.264 encoder and a desqueezed 5760×2560 FX6 clip):
the file is made in software instead, and an error never blames the sound by mistake.

Run all tests with:  python -m pytest   (tests that need ffmpeg skip themselves without it)
"""

from __future__ import annotations

import dataclasses
from pathlib import Path
from typing import ClassVar

import pytest

from listo.core import engine, video
from listo.core.presets import Settings
from listo.core.probe import probe
from listo.core.runner import FFmpegFailed, _friendly, encoder_wont_start
from listo.core.tools import capabilities
from tests.helpers import HAS_FFMPEG, ff

# What ffmpeg said for a Sony FX6 .MXF (8 mono tracks) desqueezed to 5760×2560 on a Mac.
REFUSED = """\
[aist#0:1/pcm_s24le @ 0x140609050] Guessed Channel Layout: mono
[aist#0:2/pcm_s24le @ 0x14060b7b0] Guessed Channel Layout: mono
Stream mapping:
  Stream #0:0 -> #0:0 (h264 (native) -> h264 (h264_videotoolbox))
  Stream #0:1 -> #0:1 (pcm_s24le (native) -> aac (native))
[h264_videotoolbox @ 0x14060cf80] Cannot create compression session: -12903
[h264_videotoolbox @ 0x14060cf80] Try -allow_sw 1. The hardware encoder may be busy, or not supported.
[vost#0:0/h264_videotoolbox @ 0x14060ccc0] [enc:h264_videotoolbox @ 0x600003ac5400] Error while opening \
encoder - maybe incorrect parameters such as bit_rate, rate, width or height.
[vf#0:0 @ 0x140826c00] Error sending frames to consumers: Generic error in an external library
[vost#0:0/h264_videotoolbox @ 0x14060ccc0] [enc:h264_videotoolbox @ 0x600003ac5400] Could not open encoder \
before EOF
[out#0/mp4 @ 0x600003ec4b40] Nothing was written into output file, because at least one of its streams \
received no packets.
Conversion failed!
"""


def test_guessed_channel_layout_is_not_the_problem():
    msg = _friendly(REFUSED)
    assert "channel layout" not in msg
    assert msg.startswith("The video encoder wouldn't start")
    assert encoder_wont_start(REFUSED)


def test_a_real_channel_layout_refusal_still_says_so():
    log = (
        "[aac @ 0x1] Specified channel layout '5.1(side)' is not supported by the aac encoder\n"
        "[aost#0:1/aac @ 0x2] Error while opening encoder - maybe incorrect parameters\n"
    )
    assert _friendly(log) == "This file's audio channel layout isn't supported by that format."


def test_other_failures_are_not_a_refused_encoder():
    assert not encoder_wont_start("[out#0/mp4] Error writing trailer: No space left on device")


def _hw_caps():
    """This computer's ffmpeg, pretending it has a Mac's H.264 hardware encoder."""
    return dataclasses.replace(capabilities(), hw={"h264": "h264_videotoolbox"}, hw_refused=set())


@pytest.mark.skipif(not HAS_FFMPEG, reason="needs ffmpeg")
def test_build_skips_a_hardware_encoder_refused_for_that_size(tmp_path: Path):
    src = tmp_path / "a.mkv"
    ff("-f", "lavfi", "-i", "testsrc2=s=320x240:d=1", "-c:v", "ffv1", str(src))
    info, caps, s = probe(src), _hw_caps(), Settings(video_preset="h264")
    plan = video.build(str(src), str(tmp_path / "o.mp4"), info, s, caps)
    assert "h264_videotoolbox" in plan.args and plan.hw == ("h264_videotoolbox", 320, 240)
    caps.hw_refused.add(plan.hw)
    plan = video.build(str(src), str(tmp_path / "o.mp4"), info, s, caps)
    assert "libx264" in plan.args and "h264_videotoolbox" not in plan.args and plan.hw is None
    assert any("won't take a 320×240 picture" in n for n in plan.notes)


class _MacEncoder(engine.FFmpegRun):
    """Runs the real ffmpeg, but the "hardware encoder" refuses to start (or, for a clip called
    "full", fails the way a full drive does)."""

    runs: ClassVar[list[list[str]]] = []

    def run(self, on_progress=None):
        _MacEncoder.runs.append(self.cmd)
        if "h264_videotoolbox" in self.cmd:
            if any(a.endswith("full.mkv") for a in self.cmd):
                raise FFmpegFailed("The destination drive is full.", "No space left on device")
            raise FFmpegFailed(_friendly(REFUSED), REFUSED)
        return super().run(on_progress)


@pytest.mark.skipif(not HAS_FFMPEG, reason="needs ffmpeg")
def test_refused_hardware_encoder_makes_the_file_in_software(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(engine, "FFmpegRun", _MacEncoder)
    monkeypatch.setattr(_MacEncoder, "runs", [])
    caps, s = _hw_caps(), Settings(video_preset="h264")
    clips = []
    for name in ("first", "second"):
        clips.append(tmp_path / f"{name}.mkv")
        ff("-f", "lavfi", "-i", "testsrc2=s=320x240:d=1", "-c:v", "ffv1", str(clips[-1]))

    r = engine.Conversion(str(clips[0]), probe(clips[0]), s, caps, set()).run()
    assert r.status == "done", r.message + r.log
    assert r.output and r.output.exists() and probe(r.output).width == 320
    assert "libx264" in r.command and any("Encoded in software" in n for n in r.notes)
    assert caps.hw_refused == {("h264_videotoolbox", 320, 240)}
    assert len(_MacEncoder.runs) == 2  # the hardware try, then software

    # The next clip that size goes straight to software.
    r = engine.Conversion(str(clips[1]), probe(clips[1]), s, caps, set()).run()
    assert r.status == "done" and len(_MacEncoder.runs) == 3 and "libx264" in r.command


@pytest.mark.skipif(not HAS_FFMPEG, reason="needs ffmpeg")
def test_other_hardware_failures_are_not_retried(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(engine, "FFmpegRun", _MacEncoder)
    monkeypatch.setattr(_MacEncoder, "runs", [])
    caps = _hw_caps()
    src = tmp_path / "full.mkv"
    ff("-f", "lavfi", "-i", "testsrc2=s=160x120:d=1", "-c:v", "ffv1", str(src))
    r = engine.Conversion(str(src), probe(src), Settings(video_preset="h264"), caps, set()).run()
    assert r.status == "failed" and r.message == "The destination drive is full."
    assert len(_MacEncoder.runs) == 1 and not caps.hw_refused
