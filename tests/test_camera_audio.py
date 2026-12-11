"""Pro cameras (Sony FX6 / FX9, Canon C-series) record CH1 and CH2 as two mono tracks: where Listo keeps one
sound track, they become its left and right, instead of CH2 being left out.

Run all tests with:  python -m pytest   (tests that need ffmpeg skip themselves without it)
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import pytest

from listo.core import video
from listo.core.engine import Conversion
from listo.core.join import conform_for
from listo.core.presets import Settings
from listo.core.probe import AudioTrack, MediaInfo, probe
from listo.core.tools import capabilities
from tests.helpers import HAS_FFMPEG, ff


def camera_clip(path: Path) -> Path:
    """Like an FX6 clip: four mono tracks, a loud tone on CH1, a quiet one on CH2, CH3 and CH4 silent."""
    ff(
        "-f", "lavfi", "-i", "testsrc2=s=320x214:r=24000/1001:d=1",
        "-f", "lavfi", "-i", "sine=f=440:d=1",
        "-f", "lavfi", "-i", "sine=f=880:d=1,volume=0.1",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono:d=1",
        "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono:d=1",
        "-map", "0", "-map", "1", "-map", "2", "-map", "3", "-map", "4", "-ar", "48000",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "pcm_s24le", "-shortest", str(path),
    )  # fmt: skip
    return path


def sound(path: Path) -> tuple[list[int], list[float]]:
    """(channels of each sound track, loudness in dB of each channel of the first)."""
    streams = json.loads(
        subprocess.run(
            ["ffprobe", "-v", "error", "-show_streams", "-select_streams", "a", "-of", "json", str(path)],
            capture_output=True, text=True, check=True,
        ).stdout
    )["streams"]  # fmt: skip
    stats = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-map", "0:a:0", "-af", "astats=measure_overall=none",
         "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr  # fmt: skip
    return [s["channels"] for s in streams], [float(x) for x in re.findall(r"RMS level dB: (\S+)", stats)]


def test_which_files_have_a_mono_pair():
    def info(*tracks):
        return MediaInfo(
            audio=[AudioTrack(i + 1, "pcm_s24le", ch, rate, 24) for i, (ch, rate) in enumerate(tracks)]
        )

    assert video.mono_pair(info((1, 48000), (1, 48000), (1, 48000)))
    assert not video.mono_pair(info((1, 48000)))  # one mic: stays mono
    assert not video.mono_pair(info((2, 48000), (2, 48000)))  # already stereo
    assert not video.mono_pair(info((1, 48000), (1, 44100)))


@pytest.mark.skipif(not HAS_FFMPEG, reason="needs ffmpeg")
@pytest.mark.parametrize(
    "settings",
    [
        Settings(video_preset="h264"),
        Settings(video_preset="h264", burn_timecode=True),  # the picture's filter graph carries the sound too
        Settings(video_preset="prores", keep_all_audio=False),
        Settings(video_preset="audio", audio_format="mp3"),
    ],
    ids=["h264", "h264-burn-in", "prores-one-track", "audio-only"],
)
def test_ch1_left_ch2_right(tmp_path: Path, settings: Settings):
    src = camera_clip(tmp_path / "FX6.mov")
    r = Conversion(str(src), probe(src), settings, capabilities(), set()).run()
    assert r.status == "done", r.message + r.log
    tracks, (left, right) = sound(r.output)
    assert tracks == [2]
    assert left == pytest.approx(right + 20, abs=2)  # CH1 (loud) left, CH2 (a tenth as loud) right
    assert "Kept audio tracks 1 and 2 (of 4) as left and right." in r.notes


@pytest.mark.skipif(not HAS_FFMPEG, reason="needs ffmpeg")
def test_edit_formats_still_keep_every_track(tmp_path: Path):
    src = camera_clip(tmp_path / "FX6.mov")
    r = Conversion(str(src), probe(src), Settings(video_preset="prores"), capabilities(), set()).run()
    assert r.status == "done" and sound(r.output)[0] == [1, 1, 1, 1]


@pytest.mark.skipif(not HAS_FFMPEG, reason="needs ffmpeg")
def test_joined_sound_only_is_stereo(tmp_path: Path):
    info = probe(camera_clip(tmp_path / "FX6.mov"))
    assert conform_for(info, Settings(video_preset="audio", audio_format="wav24", join=True)).channels == 2
