# Dedicated Server Content Trimming

The trimmed profile for Steam app `222860` removes client video and texture data to reduce the size of the
dedicated server installation. The public server depot includes both
categories. [SteamDB dedicated server depot](https://steamdb.info/depot/222861/), [stock VPK inventory](https://steamdb.info/depot/222861/?vpk=1988).

## Build order

1. Install or update the stock server with SteamCMD. Stop SRCDS before replacing installed files.
2. Exclude the 25 stock `.bik` and `.mov` files in `left4dead2/media/` and `left4dead2_lv/media/`. They are intro, menu,
   and other client videos.
3. Rebuild the `pak01_*` sets in `left4dead2`, `left4dead2_dlc1`, `left4dead2_dlc2`, `left4dead2_dlc3`, and `update`.
   Omit only `.vtf` entries. Preserve the path and contents of every retained entry.
4. Apply the [trimmed server profile](server-file-consistency.md) and start the server.

Keep the `left4dead2_lv` VPK intact. Keep map BSPs, bot navigation, material definitions (`.vmt`), models, scripts, and
engine files intact. Texture payloads account for the major reduction. Valve's material system also carries physical and
sound
properties. [Valve Source engine overview](https://valvearchive.com/Software/Source/Documents/SOURCE_InfoSheet.pdf).

## Windows disk usage

| Installed content                         |      Size | Saved in this step |
|-------------------------------------------|----------:|-------------------:|
| Clean Valve installation                  | 9.043 GiB |                    |
| Without the 25 videos                     | 7.563 GiB |          1.480 GiB |
| With the base VPK trimmed                 | 5.927 GiB |          1.636 GiB |
| With the DLC and update VPKs also trimmed | 4.426 GiB |          1.501 GiB |

The trimmed server directory is **4.617 GiB smaller (51%)**, based on the sum of its file sizes.
