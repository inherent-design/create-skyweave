# Pack branding

Edit the Aseprite sources, then export the PNGs below. Both documents are **32×32 RGBA** canvases. They start with the existing solid-white placeholders; finished artwork has not been drawn. PNG exports are derived files, not separate artwork masters.

| Source | Frame/tag | Export | Purpose |
| --- | --- | --- | --- |
| `pack.aseprite` | Frame 1, `resourcepack` | `resourcepack.png` | Skyweave: Visual Patches resource-pack icon |
| `pack.aseprite` | Frame 2, `datapack` | `datapack.png` | Skyweave: Resource Patches data/resource-pack icon and mod-list logo |
| `logo.aseprite` | Frame 1 | `logo.png` | General pack/client logo and source for the server icon |

The two frames in `pack.aseprite` are independent variants, not an animation. Keep each named tag on its one intended frame. Keep all three canonical PNG exports at 32×32; scale only the delivery copies when a destination needs another size. Preserve transparency and use nearest-neighbor scaling for pixel art.

## Export from Aseprite

Save the source documents first. Run these Bash commands from the repository root, setting `ASEPRITE` to your installed executable. Use `ASEPRITE=aseprite` if it is already on your PATH; the example below uses the macOS application:

```sh
ASEPRITE="/Applications/Aseprite.app/Contents/MacOS/aseprite"
"$ASEPRITE" --batch branding/pack.aseprite --tag resourcepack --save-as branding/resourcepack.png
"$ASEPRITE" --batch branding/pack.aseprite --tag datapack --save-as branding/datapack.png
"$ASEPRITE" --batch branding/logo.aseprite --save-as branding/logo.png
```

Export the complete canvas without trimming, a sprite sheet, or filename numbering. Check that the results are exactly `resourcepack.png`, `datapack.png`, and `logo.png`, each 32×32. These commands replace those derived exports; they do not install them anywhere.

## Update the resource and data packs

Once the artwork is ready, copy the exports into their existing source locations and rebuild:

```sh
cp branding/resourcepack.png authoring/visual-patches/pack.png
cp branding/datapack.png resource-patches/pack.png
python3 scripts/build-visual-patches.py
python3 scripts/build-resource-patches.py
```

Use the [documented Python/build environment](../docs/development/build.md#prepare-the-tools). The builders write:

| Source destination | Built artifact | Icon location inside the artifact |
| --- | --- | --- |
| `authoring/visual-patches/pack.png` | `overrides/client/resourcepacks/skyweave-visual-patches-0.1.0.zip` | Root `pack.png` beside `pack.mcmeta` |
| `resource-patches/pack.png` | `overrides/common/mods/skyweave-resource-patches-0.1.0.jar` | Root `pack.png`, also selected by `logoFile="pack.png"` in the mod metadata |

Resource Patches contains both server data and supporting client resources, so its current container has one shared icon. Do not edit either built archive directly. These commands prepare development outputs; use the [release build procedure](../docs/development/releasing.md) for release-stamped distributions, then [sync stopped installations](../docs/development/installations.md). A resource reload and reopening the pack screen refresh resource-pack artwork; restarting the client may be needed for a cached mod-list logo.

For another ordinary standalone resource/data pack, put the appropriate export at its archive root as `pack.png`, beside `pack.mcmeta`. The existing Parachutist equipment, Red Bull, and canopy policy ZIPs are an exception: their exact archive digests are checked by both the policy builder and Compat. Adding an icon changes those digests and needs a coordinated admission update; copying a PNG into those sources alone is not sufficient. The canopy's white item texture is gameplay artwork, not a branding placeholder to replace.

## Update the client logo

The current client icon sources are two identical 512×512 files. Scale the 32×32 logo by 16 and keep those copies aligned:

```sh
"$ASEPRITE" --batch branding/logo.png --scale 16 --save-as overrides/client/icon.png
cp overrides/client/icon.png templates/client/icon.png
```

`icon.png` is seeded, so an ordinary update preserves an existing installation's file. Prism's instance template uses `iconKey=create-skyweave`; its launcher-managed icon can also remain cached. Update an existing instance's icon deliberately through Prism if necessary, without replacing its unrelated preferences. These files do not change the Atlas favicon or companion mods' own logos.

## Update the server-list icon

Minecraft Java requires a **64×64 PNG** named **`server-icon.png`** in the server's working directory, beside `server.properties`. See the [Minecraft Wiki's icon instructions](https://minecraft.wiki/w/Tutorial:Creating_a_resource_pack). A 32×32 export cannot be used there unchanged.

Stage a nearest-neighbor 2× delivery copy:

```sh
"$ASEPRITE" --batch branding/logo.png --scale 2 --save-as overrides/server/server-icon.png
```

When introducing this file, add `server-icon.png: managed` under the existing `policies:` mapping in `empack.bindings.yml`. This makes it a pack-owned default with normal edited-file conflict protection. Reconcile/build through empack and install the updated server distribution; do not hand-edit its lock. Preserve an operator's custom icon through the installer conflict controls when appropriate.

For the original local `create-skyweave-server` installation, the installed destination is **`game/server-icon.png`**, not the installation root or a world directory. An explicitly selected manual update can place the same 64×64 PNG there while the server is stopped. Start/restart the server only when authorized, then refresh the multiplayer list to see the result.

Creating or exporting files in `branding/` alone changes no pack icons, published release, or installed client/server. The server icon and its new installation policy are not introduced by this source-template setup.
