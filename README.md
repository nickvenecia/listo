<p align="center"><img src="listo/assets/icon.png" width="128" alt="Listo icon"></p>

<h1 align="center">listo.</h1>
<p align="center"><b>Drop it in. Get it back edit-ready.</b><br>
A batch converter for video, photos and audio, with nothing else to install. Runs on Mac, Windows and Linux.</p>

---

## Download

Click the one for your computer. These links always give you the newest version.

| Your computer | Download |
|---|---|
| Mac with Apple Silicon (M1 and newer) | **[Listo for Mac (Apple Silicon)](https://github.com/nickvenecia/listo/releases/latest/download/Listo-mac-apple-silicon.dmg)** |
| Intel Mac | **[Listo for Mac (Intel)](https://github.com/nickvenecia/listo/releases/latest/download/Listo-mac-intel.dmg)** |
| Windows | **[Listo for Windows (installer)](https://github.com/nickvenecia/listo/releases/latest/download/Listo-windows-setup.exe)** · [portable .zip](https://github.com/nickvenecia/listo/releases/latest/download/Listo-windows-portable.zip) |
| Linux | **[Listo for Linux (AppImage)](https://github.com/nickvenecia/listo/releases/latest/download/Listo-linux-x64.AppImage)** · [.tar.gz](https://github.com/nickvenecia/listo/releases/latest/download/Listo-linux-x64.tar.gz) |

Not sure which Mac you have? Apple menu → About This Mac: "Chip: Apple M…" means Apple Silicon. Every version is on the **[Releases page](https://github.com/nickvenecia/listo/releases)**.

**Installing:**
- **Mac:** open the .dmg and drag Listo into Applications. The app isn't signed with a paid Apple developer account yet, so the first time macOS says it can't check it: open **System Settings → Privacy & Security**, scroll down and click **Open Anyway**. Only once.
- **Windows:** run the installer (no admin needed). If SmartScreen pops up, click **More info → Run anyway**.
- **Linux:** make the AppImage runnable (right-click → Properties → Allow executing, or `chmod +x`) and double-click it.

ffmpeg and everything else comes bundled. There's no Homebrew, Python or terminal needed.

**Updates:** every time Listo opens, it checks for a new version. When there is one, the update window opens by itself: it shows what's new, downloads the right file for your computer, swaps it in and reopens Listo (**Later** closes it; **Update to …** stays in the toolbar). You can also check any time from the round button with your initials at the top right → **Check for Updates…**, and turn the automatic check off in **Settings › General**.

**Your settings stay yours:** settings, recipes and checked captions are kept on your computer only, in Listo's folder (Settings › Your Data shows where, and **Back Up…** zips them). Undo (⌘Z / Ctrl+Z) takes back a change to the settings or the list.

## What it does

**Video**: ProRes (Proxy / LT / 422 / HQ / 4444), DNxHR (LB / SQ / HQ / HQX / 444), H.264, HEVC, AV1, WebM, GIF, half-res edit proxies, **Rewrap** (no re-encode, instant and lossless) and audio extraction.
Reads MOV, MP4, MTS/M2TS, MXF, AVI, MKV, MOD/TOD, MPG, VOB, DV, WMV, FLV, 3GP, WebM and more.

**Photos**: JPEG, PNG, TIFF, WebP and HEIC, from any of those plus **camera RAW** (CR2, CR3, NEF, ARW, DNG, RAF, ORF, RW2…). Optional resize; EXIF and color profile kept.

**Audio**: WAV (24/16-bit), AIFF, FLAC, MP3 and AAC.

**Built for footage:**
- **Tidy up after, if you like**: turn on *Move Originals to the Trash* and each original goes to the Trash once its new file has passed its check (off by default; nothing is deleted for good).
- **Your originals are never overwritten.** If a new file would land on top of the source (even `IMG_0001.MOV` → `IMG_0001.mov` on a Mac), it gets a number instead.
- Interlaced footage is detected and deinterlaced, with a choice of smooth 59.94p or film-look 29.97p.
- ProRes/DNxHR/Rewrap keep **every audio track** as uncompressed PCM at the source bit depth. Where one track is kept
  (H.264, HEVC, WebM, Audio Only), a pro camera's **CH1 and CH2** (two mono tracks, as a Sony FX6 records them)
  become **left and right**.
- **Timecode** and the **recording date and time** are carried over: every video Listo makes stores when it was shot (camcorder .MOI dates included, with your time zone), so it travels with the file when you upload, email or copy it. File dates are kept too, including "Date Created" on Mac and Windows.
- Clips without their own timecode (camcorders, phones) get **continuous timecode** that runs on from clip to clip like one tape (separate files or joined into one video), **restart at 00:00:00:00** each clip, or **match the record time** (the time of day it was shot). Burned in and stored in the file.
- iPhone **HDR** (HLG/PQ) is tone-mapped for H.264, WebM and GIF so it doesn't look washed out, and kept as HDR for ProRes, HEVC and AV1.
- Odd-sized video (screen recordings, crops) just works.
- **Light or dark**, following your computer's setting (and switching with it).
- **Hardware encoding** (Apple VideoToolbox, NVIDIA NVENC) for H.264/HEVC when your computer has it.
- Unfinished files are written to a hidden temp file, so a cancel or crash never leaves a half-written video behind.

**Links:** paste a video link (YouTube, Vimeo, Instagram and [many more](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md)) and it joins the list. Set how you want it, press Convert, and it downloads and converts in one go — pull the audio, make a GIF of a trimmed snippet, or convert it to anything else. Downloads go to *Downloads › Listo*. Uses [yt-dlp](https://github.com/yt-dlp/yt-dlp), fetched on first use and kept up to date automatically. Only download videos you have the rights to use.

**Trim:** click ✂ on any video or audio file to keep just part of it (with frame previews). Burned-in and embedded timecode follow the cut.

**Workflow:**
- **Recipes**: save your favorite format + folder + naming combos and reuse them in one click. Reset to Defaults starts over (undo brings yours back).
- **Per-file formats**: click the format tag on any file to give just that one a different format.
- **Look for review copies**: pick any LUT (`.cube` and more; the ones you used before stay in the list) and burn in timecode, the file name and the date & time the clip was shot (read from the clip, with a running clock). Choose a clean style or a **VHS camcorder** style (PLAY ►, date and clock in a VCR font). With the VHS look you can also add STOP ■ at the end and **Tape Effects**: a screen at the start and end (VCR blue, black, color bars & tone, or any color; PLAY blinks going in, STOP ■ coming out), a tracking glitch at each cut of a joined video, and random glitches if you like.
- **Frame**: desqueeze anamorphic footage (1.33×–2×), and change the shape to 16:9, 8:5, 4:3, 1:1, 4:5, 9:16, 1.85, 2:1, 2.35 or 2.39. Crop to fill, add black bars, or draw cinema bars over the picture with adjustable opacity.
- **Size** means the short edge, so 1080 gives 1920×1080 for widescreen and 1080×1920 for vertical video. It scales up too (old 720×480 camcorder footage at 1080 comes out 1440×1080, in its true 4:3 shape).
- **Captions**: Listo listens to each clip on your computer (nothing is uploaded), you check and fix the words, then they're burned in (Clean or VHS look) and/or saved as an .srt file. The speech model downloads once the first time (150 MB to 1.6 GB depending on accuracy). Check them with the Check Captions button: play the clip with sound, watch each caption light up as it's spoken, click to jump, fix or add lines.
- **Transcripts**: pick Transcript as the format for videos or audio files to save just the words that are said: plain text, text with timecode, or subtitles (.srt).
- **Play anything**: double-click a clip, or press play on the preview, to watch it with sound right in Listo. Photos show in the preview too, and audio files as their waveform.
- **Sort the list** by the date & time each clip was shot, or by name (Everio's MOV00A-style numbers included). List order is the order a joined video plays in.
- **Join into one video**: turn every clip in the list into one long video (named first-last, e.g. MOV001-MOV014.mov), matched to the first clip's size and frame rate, without a second re-encode.
- **Preview**: see one frame of any clip exactly as it will come out, side by side with the original.
- **Double-checks every file**: re-reads each new video/audio file and flags it if the length doesn't match.
- **Two at once**: optionally convert two files side by side.
- **Right-click**: on Mac, *Open With → Listo* (or drop on the Dock icon); on Windows, *Send to → Listo*. Files go into the open window.

**Naming:** build the output name from tokens, with a live preview:

| Token | Example |
|---|---|
| `{name}` | `A001_C003` |
| `{preset}` | `prores422` |
| `{date}` / `{time}` | `2026-10-08` / `143005` (shoot date when the file has one) |
| `{res}` / `{height}` | `1920x1080` / `1080p` |
| `{fps}` | `23.976` |
| `{n}` | `001` (counter) |
| `{folder}` | name of the folder the file came from |
| `{ext}` | original extension |

`{date}_{name}_{preset}` → `2026-10-08_A001_C003_prores422.mov`

Save in the source folder, in a new subfolder next to each original, or in a destination you choose (the ones you used before stay in the list). If a name is taken: add a number, skip, or replace.

## Run from source

```bash
git clone https://github.com/<you>/listo.git && cd listo
python3 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python scripts/fetch_ffmpeg.py     # downloads ffmpeg into vendor/ (or have ffmpeg on your PATH)
python -m listo                    # the app
python -m listo cli FILES --video h264 --naming "{name}_{preset}"   # command line
python -m pytest -q                # tests
```

Build the app yourself: `pyinstaller listo.spec --noconfirm` → `dist/`.

## Making a release

**Merging is releasing.** A pull request with a change people will notice also bumps `__version__` in
`listo/__init__.py` (the last number for fixes, the middle one for a new feature) and writes its notes in
`CHANGELOG.md` under that version. When it's merged, GitHub Actions builds the Mac (Apple Silicon and Intel),
Windows and Linux versions, tests each one, tags the commit `vX.Y.Z` and publishes the Release with the downloads
and the notes, all by itself. Nobody tags or releases by hand. Pull requests themselves never release.

### Optional: signing the Mac app
To get rid of the "can't check this app" warning you need an Apple Developer account ($99/yr). Add these repository secrets and the workflow will sign and notarize automatically: `MACOS_CERTIFICATE` (base64 .p12), `MACOS_CERTIFICATE_PWD`, `MACOS_SIGN_IDENTITY`, `APPLE_ID`, `APPLE_TEAM_ID`, `APPLE_APP_PASSWORD`.

## Changing the icon
The icon ("l." on a dark tile, the dot in marigold) is drawn by `python scripts/make_icon.py` into `listo/assets/icon.png`
from the app's own colors and font. The Mac and Windows icons are generated from it at build time.

## License
Copyright © Nick Venecia.

Listo's code is open source under GPL-3.0: you're welcome to read it, learn from it, change it and share it,
as long as what you share stays open source under the same license. It bundles [FFmpeg](https://ffmpeg.org) (GPL)
and other open-source components; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

### Name and icon
The name **Listo**, the "listo." wordmark and the app icon are **not** covered by the GPL. They belong to
Nick Venecia and identify the official app. If you publish a modified version, please give it a different
name and icon so people don't mistake it for Listo. Saying that it's "based on Listo" is welcome.
