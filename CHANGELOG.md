# Changelog

## 3.4.2
- **Listo is now made for Macs with Apple Silicon (M1 and newer) and for Windows.** The Intel Mac and Linux downloads have stopped; 3.4.1 is the last version for them, and it keeps working as it is. On those computers, Check for Updates now says so instead of offering a download that isn't there

## 3.4.1
- **Both camera channels make it into your share files.** Cameras like the Sony FX6 and FX9 and Canon's C-series record CH1 and CH2 as two separate mono tracks, and H.264, HEVC, WebM and Audio Only kept only CH1. Now CH1 is the left and CH2 the right of one stereo track, and the file's notes say so. ProRes and DNxHR still keep every track separate for your edit (Keep Every Audio Track)
- **Very large videos convert on a Mac.** A Mac's H.264 hardware encoder won't take some very large pictures, like a Sony FX6 open-gate clip desqueezed to 5760 × 2560 at its original size, and the conversion failed. Now Listo makes that file in software instead (slower, at the quality you picked), says so in the file's notes, and goes straight to software for the rest of the batch at that size. The same goes for NVIDIA's encoder on Windows and Linux
- **No more blaming the sound by mistake.** That failure said "This file's audio channel layout isn't supported", because cameras that record each channel as its own mono track always print a harmless note about channel layouts. Listo now only says that when the sound really is the problem, and says when it's the video encoder that wouldn't start

## 3.4.0
- **A new look, from the FeatureSoup family.** Listo now looks like it was made alongside FeatureSoup, in FeatureSoup's own colors: cool graphite grays instead of warm charcoal, Convert To sitting flush with the window's edge, and your files on a card of softly striped rows, set on a work area with curved top corners. Light and dark both
- **One clear main button.** Convert and the round + are now white on the dark look and near-black on the light one, so the thing to press next always stands out. Buttons, dropdowns and fields are soft fills with no outlines
- **Color only where it means something**: how far along a file is, a switch that's on, what's done, what needs a look. Picked files and menu rows light up in a calm gray instead of the accent
- **Marigold is a touch brighter**, FeatureSoup's golden yellow. The separate Yellow accent is gone, since it now looked the same; if you had picked it, Listo uses Marigold
- **No more sidebar: the title is the menu.** Click **All Files ⌄** at the top for Videos, Photos, Audio, To Convert, Done or Need a Look, each with how many files it holds, the way FeatureSoup's pages work. Your files get the room the sidebar took. Settings, Send Feedback and Check for Updates are under the round button with your initials, top right
- **Convert To's title is a menu too**: **Every File**, or just the **Video**, **Photo** or **Audio Settings**, so a long panel shows only what you're working on. It follows the list: pick Videos at the top and Convert To shows the video settings
- Titles are bolder and tighter, and the toolbar is a little shorter
- **Convert the same files again.** Once a batch is done, the button under the list reads **Convert 9 Files Again** and converts them with the settings as they are now: change a setting, press it, done. You get new files and the earlier ones stay. Right-click a file, or press the round arrow on its row, to convert just that one again
- **Clean Up**, beside Show Files once a batch has run: **Clear Finished**, **Clear All…**, and **Move Originals to the Trash…**, which asks first and only takes the originals of files that converted without a problem. You can put them back from the Trash. Also in the Edit menu, and on a converted file's right-click. The automatic switch in Advanced is still there for every batch
- **Listo opens as a compact window** (1200 × 780), centred, instead of filling the screen, so it sits beside the Finder or your editor and files drag straight in. Make it bigger and it remembers. On a Mac, double-clicking the title bar still fills the screen, and double-clicking again brings it back to the compact size

## 3.3.0
- **A link downloads when you press Convert, not before.** Add a link and it waits in the list as Ready, so you can set the format, the name and where it's saved first. Convert then downloads it and converts it in one go. Stop puts it back to waiting. Joining, or captions on? The links download first and converting starts by itself once they're in
- **Move Originals to the Trash** (Convert To › Advanced Options › After Converting, off unless you turn it on): once a file has converted and passed its check, its original goes to the Trash (the Recycle Bin on Windows), so only the new file is left. Nothing is deleted for good: you can put it back from the Trash. A file that failed, was skipped or needs a look keeps its original, and so does a clip you only made a transcript of. Joined clips go once the joined video is finished. The row says "Original in the Trash"

## 3.2.1
- **H.264 (.mp4) is the starting format for videos**, the one that plays everywhere (it was ProRes). ProRes and the rest are one click away in Format. If you've used Listo before it keeps the format you have now; **Reset to Defaults** switches it to H.264
- **A download's percentage is never cut off.** A link's row used to show "Downloading 4…" at 40%: the words now get the whole status column, and when room runs short the time left goes first, so the percentage always shows. Point at the row to read everything

## 3.2.0
- **Sort the list** by **Date & Time Shot** or by **Name**: the round arrows button beside the +, a right-click on the list, or Edit › Sort By. The list's order is the order a joined video plays in, so sorting by when it was shot puts camcorder clips back in the order you filmed them, whatever their names. Sorting by name counts like the Finder (Clip 2 before Clip 10) and knows JVC Everio's numbering (MOV009, MOV00A … MOV00F, MOV010). ⌘Z puts the old order back
- **Export just a transcript.** Pick **Transcript** as the format for videos or audio files and Convert saves only the words that are said, as a text file next to each one. Choose the layout: **Plain Text**, **With Timecode** (each paragraph starts with the same timecode as the converted video) or **Subtitles · .srt**, and the language and accuracy right there. Listo listens on this computer, in the background, as soon as you pick it
- **Photos and sound in the preview.** Pick a photo and the preview shows it (RAW and HEIC too). Pick an audio file and it shows the waveform, with a line where it's playing, and plays it. The ‹ › arrows step through every file, and the Photos and Audio places preview their own files. The bigger Preview window does the same
- **Reset to Defaults**: the round arrow at the top of Convert To (or Edit › Reset Settings to Defaults…) puts every setting back to how Listo starts, after asking. Undo brings yours back, and your recipes stay
- **Scrolling past a setting leaves it alone.** Scrolling Convert To with the pointer over a dropdown used to quietly hand that dropdown your keyboard, so the next ↓ changed it (a format, a timecode choice) instead of moving to the next file. Now the arrow keys stay with your list until you click a setting
- **The file list keeps pace with your trackpad.** A small two-finger swipe used to send the list flying past several clips; now it moves exactly as far as your fingers, like the right panel. A mouse wheel still scrolls the list in steps

## 3.1.1
- **Words are never cut off.** The bar under the list ends a long summary in "…" instead of chopping it mid-word (point at it to read it all), and its buttons always show their whole names, even on the smallest window
- **Windows can't be shrunk past their words.** Dragging a window like a file's details or About Listo smaller stops before any line gets cut off at the bottom
- **Ready for wider fonts**: the start tiles' words move onto a second line rather than run past the tile's edges; a name too long for a sidebar row or a switch ends in "…" with the whole name in its tooltip

## 3.1.0
- **Convert To is about all your files, and acts like it.** It slides in when you add files and goes away when the list is empty, so the start tiles get the whole window. Clicking a clip only changes which clip the preview shows: the panel stays where it is (Esc and clicking empty space just deselect). Closed it with its ✕? The round sliders button at the top right brings it back, or ⌥⌘I
- **No more Video / Photo / Audio tabs.** Convert To shows a heading for each kind of file you've added, with how many there are: **9 Videos**, **2 Photos**, **1 Audio File**, each with its own settings under it. Only videos in the list? You only see video settings. Files you gave their own format on their row are counted beside the heading ("· 1 with its own format"), and the row's menu says **Same as the Other Videos** to put one back
- **Settings where you'd look for them**: a file per clip or **Join Into One Video**, and **Keep Every Audio Track**, are in the video card. **Captions** has its own fold. **Image** is now **Picture** (frame, LUT, interlaced), so it isn't mistaken for photos. **Hardware Encoding** and **Convert Two Files at Once** are under **Advanced**, because they're for every file, photos too
- **Folded groups say what's on**, like "Burn-In · Timecode, File Name" or "Picture · 2.39:1, LUT", instead of "2 changed"
- **The preview says where it is in the list**: "A001_C001.MOV · 1 of 9"

## 3.0.0
- **A new window.** On the left, your files by kind (All Files, Videos, Photos, Audio) and by how far along they are (To Convert, Done, Need a Look), each with a count. In the middle, the list, with a search at the top and the progress and **Convert** under it. On the right, **Convert To** slides in with everything about how the files come out: the live preview on top, then the recipe, format, Image, Burn-In, Encoding and where they're saved. Close it with its ✕ or Esc; it comes back when you click a file
- **Light and dark, your way**: Listo follows your computer (and switches with it while it's open), or pick Light or Dark in **Settings › General**. Pictures, previews and thumbnails always sit on black, like a monitor
- **Pick an accent color** in Settings › General. Marigold is Listo's own; there are eight others
- **Settings** (⌘, or the menu at the bottom of the sidebar): General (appearance, accent color, automatic updates), Keyboard Shortcuts (every key), and Your Data (where Listo keeps its files, **Back Up…**, Storage & Cache, the debug console and the log)
- **Undo and redo** (⌘Z / ⇧⌘Z, Ctrl+Y on Windows): take back a change to the settings, files taken off the list, their order, or one file's format or trim
- **Drag files into order** by the grip at the left of each row. The order is the order a joined video plays in and the order Continuous Timecode runs in
- **Removing asks first**: Delete or Backspace names the files before taking them off the list (your files themselves are never touched), and ⌘Z puts them back. Right-click a file for everything you can do with it
- **The file list is faster** with hundreds of clips: it's drawn in one go instead of one widget per file
- **Updates show themselves**: every time Listo opens it checks for a new version, and if there is one the update window opens by itself (Later closes it; Update to … stays at the bottom of the sidebar)
- **Send Feedback** (the sidebar's menu or Help): an idea or a problem, kept on your computer until sending is switched on
- **Your settings are in one file**, settings.json in Listo's folder, written safely so a crash can never leave it half-saved. Settings and recipes from earlier versions come across by themselves the first time (the old copy is left as it was). Anything that can't be read is kept aside, never overwritten, and that includes captions you checked by hand
- **Timecode choice** (Burn-In › Clip Info) for clips without their own timecode (camcorders, phones): **Continuous Timecode** (one Convert is one tape: each clip carries on where the last one ended, now for separate files too, not just a joined video), **Restart Timecode Each Clip** (every clip from 00:00:00:00, also inside a joined video) or **Match Record Time** (the time of day it was shot, like a pro camera's time-of-day timecode). It's burned in and stored in the file, so Resolve and Premiere read the same numbers, and the previews show it. Clips with real timecode keep theirs. Command line: `--timecode continuous|restart|record`
- **Where** reads like the LUT dropdown: **In Source Folder**, **Create Subfolder**, the folders you picked before, then **Choose a Destination…**. No more Change… button
- The LUT dropdown lists the LUTs you picked before, then **Choose a LUT File…**; the LUT folder option is gone
- A new app icon: "l." on a dark tile, the dot in marigold
- **Starting is one click**: an empty list shows three tiles, **Add Files…**, **Add a Folder…** and **Add a Link…** (or drop files anywhere on the window)
- **The bar under the list is calmer while converting**: how far along it is sits beside the title ("3 of 9 done · About 2 min left") with the progress bar under both, and Pause and Stop are round icons. The time left is for the whole batch and stays steady: no more flipping back to "working out how long this will take" each time a new file starts, and paused time doesn't count
- **More room around each file's picture** in the list
- **Messages are easier to notice.** They float over your list, just above the bar, and rise in and fade away: a green check when something worked, a yellow sign on a yellow card when it didn't, and a dark card on the white page in the light look. Long ones stay up long enough to read, resting the pointer on one keeps it up, and they never get in the way of a click
- **What's new reads better** in the update window: a dot before each change, small section labels, links in the accent color, in Listo's own type
- Pasted and dropped links are checked more strictly before they're downloaded

## 2.3.2
- **The recording date and time travel inside the file**: every video Listo makes (MP4, MOV, WebM) now stores when it was shot, in the places Apple Photos, Finder, DaVinci Resolve, Premiere and Listo read: the standard creation time and Apple's creation date with your time zone. Camcorder .MOD clips get the date from their .MOI (with this computer's time zone for that day, daylight saving included), so you can upload, email or copy the new file, delete the .MOD and .MOI, and the real date stays. It's the same time the Date & Time burn-in shows: a trimmed clip gets the time of its new first frame, a joined video its first clip's time, and a clip that already had a creation time keeps it. File dates (Finder's "Created") are still copied as before

## 2.3.1
- **Glitches look like real tape, and no two are the same**: no more confetti of identical white dashes or a blocky band. Now the lines drift unevenly and jitter one by one, a band of lost tracking rolls through with streaky analog noise (every line different, ragged edges, torn lines leaving black at the left edge like a real VCR), a few lines get a fading streak of snow, the bottom bends and the picture sometimes hops. Every glitch gets its own shape, speed, position and strength, different for every clip
- **Burn-In is tidier**: with the VHS look, a **VHS Tape** section right under Clip Info holds four dropdowns that read top to bottom: what shows at the start (PLAY ► / ● REC / nothing), at the end (STOP ■ / nothing), the start & end screen (none / VCR blue / black / color bars & tone / custom color) and glitches (none / at each cut / now and then / often; the random ones also glitch the cuts). Old recipes keep their cut glitch
- **Updates inside Listo**: once a day Listo checks GitHub for a newer version; an **Update to …** button appears in the bottom bar, shows what's new, downloads the right file for your computer (checked against GitHub's fingerprint), swaps it in and reopens Listo. Also in ⋯ → Check for Updates…, where the daily check can be turned off
- **Download links that always give the newest version** at the top of the README (Mac Apple Silicon / Intel, Windows, Linux)
- The old SimpleConverter code (legacy/) is gone from the project; it stays in the history
- Tape glitches tear what's on the tape (picture, date, timecode, REC) but never PLAY / STOP or captions, which the VCR draws on top, like a real VCR
- **STOP ■ at the End** is its own switch under the PLAY badge (VHS look): STOP comes up for the last moment of the video like pressing stop on a VCR, carrying on to the end screen if there is one
- **Tape glitches look like real lost tracking** now, modelled on ntsc-rs (the open-source VHS emulator used as an After Effects / Resolve plugin): the lines wave sideways, a band of torn lines and snow rolls up the picture, the bottom bends (head switching), the picture hops, color slips and drops out, and the sound flutters, goes dull and crunches. It hits at once and settles, about a third of a second at each cut
- **Start and end screen**: VCR blue, black, SMPTE color bars with a 1 kHz tone, or any color you pick
- Tape Effects only show (and only apply) with the VHS Camcorder Look
- Tape Effects feel more like a real VCR: the glitch at joined cuts is shorter (about 6 frames) and subtler (a small sideways jolt, a faint band, a touch of color split), random glitches last a third of a second at most. With the blue screen and the VHS PLAY badge, PLAY blinks on the blue screen and carries on into the footage; at the end, **STOP ■** comes up on the last frames of the clip and stays on the blue screen, like pressing stop
- **Tape Effects** (Burn-In group): VCR blue screen at the start and end, a tracking glitch at each cut of a joined video, and random glitches now and then or often. The picture jitters, a noise band rolls through, colors split and the sound crunches; random moments are the same in the preview and the file
- **Storage & Cache** (the ⋯ menu in the bottom bar, or Help): see what Listo keeps on your computer (speech models, saved captions, link tools, logs, small extras), how big it is, and delete any of it. Settings, recipes and your files are never touched
- The bottom bar's ⋯ menu holds Storage & Cache, the Debug Console, the log file and About, on every system
- Joined videos: clips without their own timecode (camcorder .MOD, phones) get a counter that keeps running from clip to clip like a tape, through the whole joined video (each Convert is a new tape, from 00:00:00:00); clips with real timecode keep theirs. The VHS PLAY badge blinks only at the start of the joined video
- Space plays and pauses in every player (Export preview, Preview window, Check Captions), even when a button or dropdown has focus
- Player clocks read like time (00:18 / 07:29, hours when needed)
- Previous / next clip arrows beside Play in the Export preview, the Preview window and Check Captions; in the Export preview they also select that clip in the list, and a playing clip keeps playing
- Captions and Join Into One Video start off each time Listo opens (everything else is remembered; recipes still carry them)
- Every player (Export preview, Preview window, caption check, double-click) opens on the first frame instead of partway in
- **Much faster with big lists**: reading 400 clips used to keep the window busy for over 3 minutes; now about 10 seconds, and it stays responsive the whole time
- **Debug console**: the terminal icon in the bottom bar (or Help › Open Debug Console) opens a terminal window that shows everything Listo does as it happens: each file, the exact ffmpeg command, how long it took, and what went wrong if something fails. Run from a terminal, Listo prints the same there
- New app icon: the "listo." wordmark
- Mac: the title bar is dark like the rest of the app, with the "listo." logo in the middle, in line with the window buttons (one bar, drag it to move the window) (Windows and Linux get a dark title bar too)
- The file count left the top of the Files panel (the bottom bar already shows it)
- After joining, the bottom bar says how many clips were joined into one video
- Fix: a preview frame at the very end of a camcorder clip (with burn-ins on) could keep ffmpeg busy at full speed for a minute; previews stay just before the end, and burn-in layers always stop with the clip
- Fix: a crash when playing some camcorder clips (.MOD) on a Mac. Playback inside Listo no longer uses the Mac's hardware video decoder, and a clip only opens in the player once you press Play. Any hard crash is now written to crash.log next to the log file
- Changing caption accuracy (Fast / Balanced / Most Accurate) or picking a language now redoes the captions in the background; clips you fixed by hand ask first
- **Play videos inside Listo**: double-click a clip to play it with sound; the Export preview and the Preview window play too. Paused shows the exact result (LUT, frame, burn-ins, captions); playing shows the clip with its captions
- **Check Captions is its own button** (above Convert, with how many are new). Convert no longer stops to open it
- Caption check: click any line to jump there; **Add Caption** writes a new one where the clip is paused
- Joined videos are named after the first and last clip (e.g. MOV001-MOV014.mov), in whatever naming style you picked
- The live preview opens on a moment with a caption, and says "No speech heard in this clip" when there's nothing to caption
- **No more freezing when captions turn on**: speech-to-text now runs in its own low-priority process, so the window and the live preview stay smooth while the speech model loads and listens
- **Play in Check the Captions**: play the clip with sound; the caption on screen is drawn over the picture in the real look, its line lights up and the list follows along. Click a time to jump there; Space plays and pauses
- **Join Into One Video** (Export → Videos, with 2+ videos in the list): every clip, in list order, becomes one long video. Clips are matched to the first one (size, frame rate, sound; silent clips get silence) and put together without a second re-encode. Burn-ins, captions and trims still apply per clip, and the .srt covers the whole video
- VHS captions are ALL CAPS, like closed captions on tape (the clean look keeps the words as spoken)
- On/off settings are now switches in full-width rows (label left, switch right) instead of checkboxes
- Panels no longer shift or squeeze when a group opens (the scroll bar's space is always kept)
- Hover tips have rounded corners
- Each clip's length comes first in its details, so it's never cut off
- The window reads as three numbered steps: **1 Files → 2 Convert To → 3 Export**, with matching headers and equal side panels; the logo sits in the empty drop area
- Cleaner sample picture for the preview: a soft colour gradient instead of a test pattern
- Fix: Preview window crashed when opened with clips in the list
- VHS look: much subtler colour fringing (1 px at 1080, a third of the strength)
- Captions use half the processor on the first run too (while the model downloads)
- **New layout**: settings on the left, your files in the middle, and an export panel on the right with a **live preview** of the selected (or first) clip — or a test pattern when the list is empty — plus where files go, their names and the Convert button. Click the preview for a bigger one you can scrub
- **Captions are made in the background** as soon as they're on (low priority, half the processor), with progress on each clip's CC icon; Convert opens the check once they're ready. Previews show sample text until the real words exist
- Groups renamed: Image, Burn-In, Encoding. Labels are in Title Case; no more all-caps section labels
- Fold arrows and icon buttons no longer go dark after you click them
- **Captions**: Listo listens to each clip on your computer (faster-whisper; nothing is uploaded), you check and fix the words, then they're burned in on top of everything (bars and burn-ins included). Clean or VHS look, black background on/off, words per line, 1–3 lines, text size, any language or auto-detect (follows people switching between Spanish and English). Optional .srt file. Click CC on a clip to check its captions any time
- **VHS look redone**: solid letters with a black outline, a little tape softness and colour fringing (no more milky glow). Badge choice: PLAY ► (blinks for the first seconds, then goes away), ● REC (red dot blinking) or none
- **Advanced options** are three groups: Picture, Text on screen, Sound & speed (each folds on its own and says how many settings are changed)
- **Menus**: File / Edit / View / Help with shortcuts (in the Mac menu bar; hidden on Windows and Linux so the window stays clean, shortcuts still work)
- Same-named clips (JVC restarts MOV01A in every PRG folder) never skip or replace each other: the second gets its folder's name (MOV01A_PRG002.mp4), and the list shows each one's folder
- JVC camcorder clips (.MOD / .TOD) read their matching .MOI automatically: real recording date (for Date & time burn-ins and {date} names) and the true 4:3 / 16:9 shape. .MOI and other camera sidecar files are left out of the list
- **Burn-ins work with any copy of ffmpeg**: Listo draws the text itself (no more greyed-out checkboxes with Homebrew's ffmpeg); timecode is frame-accurate, drop-frame included
- **Preview**: see one frame of the selected clip (or the first) exactly as it will come out, compare with the original, scrub to any moment
- **Upscaling**: Size is the size you get, up or down (720×480 4:3 camcorder footage at 1080 → 1440×1080, true shape)
- Scrolling over a dropdown or slider scrolls the panel instead of changing it
- Options only show when they apply (burn-in style, hardware encoding, interlaced footage, …)
- Camcorder .MOD / .VOB: burned-in timecode starts on the first frame, sound stays in sync
- **Advanced options**: the sidebar shows Format, Quality and Size; Frame, Interlaced footage, LUT, Burn in, Speed and Audio fold away (the header says how many are changed). Export options folds away Name taken and After converting the same way
- Burn-ins stay inside the picture: never on cinema bars or black bars, and sized to the picture
- **Burn in** is its own section: Timecode, File name and new **Date & time** (when the clip was shot, read from the clip, with a clock that runs as it plays), in a **Clean** or **VHS camcorder** style (VCR OSD Mono font)
- **Frame** section: anamorphic desqueeze (1.33×–2×), aspect ratios (16:9, 8:5, 4:3, 1:1, 4:5, 9:16, 1.85, 2:1, 2.35, 2.39) with Crop to fill, Add black bars, or Cinema bars on top with adjustable opacity
- Size now means the short edge (vertical video stays sharp), plus a 1440 option
- Phone clips: the recording time is read in the time zone it was shot in
- Non-square-pixel footage (DV, HDV) keeps its real shape when reshaped
- The list button opens a menu (Remove selected, Clear finished, Clear all) and uses a clear-list icon, so nothing is removed by accident
- Old recipes turn new options off instead of leaving them as they were
- Select files in the list like in Finder (click, ⌘-click, Shift-click, ⌘A) and press Delete / Backspace to remove them; the trash icon removes the selection, or clears the list when nothing is selected
- Dropdown lists have a rounded highlight and proper row spacing on every computer (was square on Mac)
- Add is now a + icon next to the trash
- README: the Listo name and icon belong to Nick; forks should use their own
- Export options: Where, Name and "Name taken" are dropdowns; all naming buttons show when building your own pattern
- Every button, dropdown and text field is the same height; spacing, type and colors follow one set of rules ([DESIGN.md](DESIGN.md))
- Linux download is now one double-clickable file (AppImage)
- Safer setup: the link tools Listo downloads are checked against their published checksums before use
- Only your own user account can send files to an open Listo window
- Problems are written to a log file (`listo.log` in Listo's data folder) to make bugs easier to track down
- No more leftover folders in the system temp folder after each launch
- Code reorganized (`listo/core` for converting, `listo/ui` for the window) with code rules in [CONTRIBUTING.md](CONTRIBUTING.md); ruff checks every change

## 2.2.0
- **Add a link**: paste a YouTube / Vimeo / Instagram link (or drag it from your browser, or ⌘V) and it downloads into the list, ready for any format — Audio only, GIF, H.264, ProRes…
  yt-dlp and Deno are fetched the first time and yt-dlp keeps itself up to date (daily check)
- **Trim** any video or audio file: pick start and end with frame previews; timecode follows the cut
- Paste a link right in the drop area
- Recipe is always a dropdown (save / update / delete live inside it)
- Format, flavor and quality are dropdowns
- LUT dropdown: your LUT folder + recently used LUTs, one click to apply
- "Save options" renamed "Export options" (short button in the bottom bar)
- Menus and dropdowns have truly rounded corners; menu icons stay readable when highlighted
- One **+ Add** button (files, a folder or a link) and a trash icon to clear the list
- Adding new files after a batch clears the ones that converted fine (failed / flagged ones stay)

## 2.1.0
- Top bar merged into the list toolbar (logo, Add files, Add folder, Clear list in one row)
- Less explanation text: one-line format rows with the file extension; details moved into hover tips
- Formats are one flat list again; recipes are only the ones you save
- Recipes: save your own combos of format, folder and naming
- Per-file formats: click a file's format tag to change just that file
- LUT (.cube) and burn-in timecode / file name for review copies
- Every converted video/audio file is re-read and checked against the original's length
- Convert two files at once
- Settings no longer lock during a batch; each file keeps the settings it was queued with
- Save options moved next to Convert and redesigned (live example, simple name styles, friendly token buttons)
- Add files / Add folder moved above the list; Clear dropdown replaced
- Smaller, more compact window
- Second launches (Open With / Send to) hand their files to the open window

## 2.0.0: SimpleConverter becomes Listo

A ground-up rewrite in Python so it runs on Mac, Windows and Linux, ships with ffmpeg inside, and builds downloadable apps on GitHub.

### Fixed (from SimpleConverter)
- **Could overwrite the original file.** `IMG_0001.MOV` → ProRes in the same folder wrote `IMG_0001.mov`, which is the same file on a Mac disk. Originals are now never overwritten.
- Files with the same name silently replaced each other (e.g. two cards' `00000.MTS` into one folder). Now: add a number, skip, or replace — your choice.
- ffmpeg could freeze mid-file on footage that prints lots of warnings (its error output was only read at the end).
- WAV/AIF/AIFF were accepted but always failed.
- "ProRes 422" was actually ProRes 422 HQ.
- Only the first audio track was kept; ProRes audio was cut to 16-bit.
- H.264 failed on odd-sized video.
- iPhone HDR came out washed-out in H.264.
- Unsupported files (MXF, TS, VOB, DV, WebM…) were silently ignored. Most are supported now, and the rest say why.
- Quitting mid-conversion left ffmpeg running (frozen, if paused). No cancel button.
- Confusing statuses ("Queued" for the active file); errors popped up mid-batch, and only the last one was shown.
- Files dropped in during a batch were never converted; duplicates could be added.
- Python port: drag-and-drop was broken and the done counter never moved.

### Also fixed during review
- "Replace" can no longer overwrite a *different* original (e.g. the JPEG in a RAW+JPEG pair)
- Naming keeps original file names exactly (proxies relink in Resolve/Premiere)
- WebM/H.264 no longer fail on 4-channel or 5.1 camera audio (downmixed to stereo for share formats)
- Correct color matrix when converting HDR to standard range
- 16-bit / float grayscale and CMYK photos convert with correct tones and colors; RAW no longer double-rotates
- Clear messages for Rewrap of VP9/AV1 and for clips too small for DNxHR/AV1
- Batch no longer gets stuck if a file is removed while it's still being read
- Clear dropdown replaced with "Remove finished" / "Clear list" above the queue
- Smaller app: unused Qt translations and plugins left out

### New
- New name, new UI: queue cards with thumbnails and file info, per-file progress and ETA, details for every result
- Photos: HEIC, camera RAW, JPEG, PNG, TIFF and WebP in and out (HEIC out too), with resize and EXIF kept
- More video: ProRes flavors, DNxHR, HEVC, AV1, WebM, GIF, edit proxies, Rewrap, audio extraction, resize
- Audio: WAV 24/16, AIFF, FLAC, MP3, AAC
- Naming templates with tokens and a live preview
- Save next to the original, in a subfolder, or in one folder
- Hardware encoding (VideoToolbox / NVENC), timecode and creation-date carry-over, deinterlace choice
- Drop files on the Dock icon; command-line mode (`python -m listo cli`)
