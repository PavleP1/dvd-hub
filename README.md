# NOVA Media System — DVD Edition

NOVA is an interactive **DVD-Video** menu system for a conventional DVD player. It is not a JAR, Android app, web page, or computer program running on the player.

## Build and download

1. Open the [GitHub Actions page](https://github.com/PavleP1/dvd-hub/actions).
2. Select **Build NOVA DVD**.
3. Choose **Run workflow** and the `main` branch, then confirm.
4. Wait for the run to finish. A failed run does not create a release.
5. After a successful run, open [Releases](https://github.com/PavleP1/dvd-hub/releases).
6. Open the newest **NOVA DVD Build** release and download **NOVA_MEDIA.iso**.

The workflow also stores a temporary Actions artifact named `nova-dvd-iso`, but the GitHub Release is the recommended download.

## What to do after downloading the ISO

### 1. Test it on a computer first

- Install/open VLC Media Player.
- In VLC choose **Media → Open File** and select `NOVA_MEDIA.iso` (or mount the ISO and open its DVD structure).
- Check that the first menu appears and that the remote-style navigation works with the keyboard: arrow keys to move and Enter to select.
- If VLC cannot open the ISO or the menus do not navigate correctly, report the failed Actions run or attach a screenshot before burning a disc.

### 2. Burn the ISO to a DVD

You need a computer with a DVD writer and a blank DVD-R or DVD-RW.

**Windows**
1. Right-click `NOVA_MEDIA.iso`.
2. Choose **Burn disc image**.
3. Select the DVD writer.
4. Use a moderate supported write speed and enable disc verification if offered.
5. Start burning and wait until the disc is finalized.

**Important:** Burn the ISO *as a disc image*. Do not drag the ISO file onto a data DVD, and do not extract its files onto the disc.

### 3. Play it on the DVD player

1. Connect the DVD player to the TV.
2. Select the correct TV input (AV/Composite or SCART, depending on the cable).
3. Insert the finalized disc.
4. Use the DVD remote's arrow keys and OK/Enter to navigate. The MENU/TOP MENU key should return to the main menu if supported by the player.

NOVA is authored for **PAL DVD-Video: 720×576 at 25 fps, 16:9 anamorphic**. A TV or player may upscale the picture, but the disc is not native 1080p.

## Adding your own videos

**Video importing is not implemented in Build 01 yet.** The `media/videos/` folder is reserved for this feature; placing MP4 files there today will not add them to the DVD. The current Media menu is intentionally a placeholder. Do not expect a new video to appear just by uploading it to GitHub.

For a future video-enabled build, the intended process is:

1. Put your own video files in `media/videos/` (use clear names such as `family-trip.mp4`).
2. Commit/push those files to the repository.
3. Run **Build NOVA DVD** again.
4. The video-authoring step must convert each source to DVD-compatible PAL MPEG-2 video and DVD audio, create DVD title entries, and add selectable items to the Media menu.
5. Download the newly generated ISO from the newest release and burn it again.

The source video can be MP4, MOV, or MKV, but the DVD player cannot play those files directly from a DVD-Video disc. They must be converted and authored into the DVD-Video format. The final menu and videos must also fit on the blank disc (a single-layer DVD is commonly marketed as 4.7 GB).

Until that video-authoring step is added to the build scripts, keep the folder as a placeholder and don't upload large videos expecting them to work. Use videos you have permission to copy.

## Current Build 01 features

- English and Serbian language selection.
- Home screens, theme choices, settings, About and remote-control guide.
- A branching Signal Hunt menu puzzle.
- Media-library placeholder (no video playback in this build).
- DVD remote navigation.

## Technical build

GitHub Actions installs `ffmpeg`, `dvdauthor` (including `spumux`), `genisoimage`, and Pillow, generates the menu artwork, encodes PAL menu streams, authors the DVD structure, and publishes `NOVA_MEDIA.iso` as a GitHub Release after a successful build.

For a local Ubuntu/Debian build:

```bash
sudo apt update
sudo apt install -y ffmpeg dvdauthor genisoimage python3-pil
bash build.sh
```

The resulting ISO is `build/NOVA_MEDIA.iso`.
