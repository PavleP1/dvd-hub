# NOVA Media System — DVD Edition

This repository builds a PAL DVD-Video version of NOVA using GitHub Actions.

## Build

Open **Actions → Build NOVA DVD**, select **Run workflow**, and start the workflow. The finished `NOVA_MEDIA.iso` is uploaded as a workflow artifact named `nova-dvd-iso`.

The project targets standard PAL DVD-Video (720×576, 25 fps, 16:9 anamorphic). It is designed for DVD-player remote navigation; it is not a Java/HTML application and cannot run arbitrary real-time games on a conventional DVD player.

The current build includes English/Serbian menus, home screens, theme choices, settings/help pages, and a branching Signal Hunt puzzle. The media library is a placeholder. The DVD authoring process requires `ffmpeg`, `dvdauthor`/`spumux`, and `genisoimage`.

## Local build

On Ubuntu/Debian install `ffmpeg dvdauthor genisoimage python3 python3-pil`, then run `bash build.sh`.
