# Filming

Flashback records gameplay for later playback, camera editing and video export. Flashback NeoForge Fixed supplies the Connector, Create and Sable replay adaptations. CMDCam provides camera control during live gameplay. Pixelshot adds high-resolution screenshots and an orthographic camera. Isometric Renders exports images of selected world areas, blocks, items, and entities through the existing Connector bridge. These capture tools install on clients only; a dedicated server does not need them.

## Record and export a take

1. Enter the world, open the pause menu, and start recording through Flashback’s controls. Recording is manual.
2. Record a short take in an already generated area. Finish through the pause menu, or disconnect to finish automatically.
3. Open the saved replay from Flashback’s main-menu entry. Move its camera away from the recorded player, add camera keyframes, and preview the shot.
4. Export a short range before committing to a long render. On Apple Silicon, choose an encoder Flashback actually lists; the checked native H.264 encoder is `h264_videotoolbox`.

Quicksave is on: finishing saves with default values instead of opening Save Replay. It does not start recording. Initial export preferences are 1920 × 1080 at 30 frames per second, H.264/MP4 with game audio and no supersampling. Export preferences remain editable. Voice-chat recording and the tip-of-the-day popup are off by default.

The initial replay view can overlap the recorded player’s model. Camera keyframes control the exported movement; moving the preview camera alone does not establish a path.

For a clean Euphoria recording, disable **Display shader in-game messages** in Euphoria Patcher's configuration (`display.doDisplayShaderInGameMessage` in `config/euphoria_patcher/settings.toml`). Its shader update banner can remain visible when the ordinary HUD is hidden. This is a personal presentation choice; the pack retains the existing notification default.

Rendering a replay can take longer than the footage's running time. Record short takes in already generated areas, preview at modest settings and export at the final shader quality separately from heavy server generation. The initial local-player recording rate is 20 updates per second; raise it only when a shot needs smoother recorded local motion and the host has headroom.

For a separate editing installation, use [Replay Studio](../../tools/replay-studio/README.md). It keeps the pack's content and shaders while excluding optional optimization mods that can suppress or change export rendering. Copy replay ZIPs together with their editor states to preserve camera work. Existing world loading is expected from the retained content but has not been natively qualified in this snapshot; use world copies.

Disable Dynamic FPS before exporting in the ordinary playable pack, particularly when leaving Minecraft in the background. Its installed NeoForge build can skip export draws after Flashback clears the capture target, producing black encoded frames. Replay Studio excludes it. **Dummy Render Frames** renders extra frames before every saved frame: eight means nine scene renders per saved frame, rather than eight warm-up frames only at cuts. Start at zero and test a short range before raising it for temporal shader effects. AAC avoids the installed audio writer's incompatible Opus sample format.

## Screenshots and object renders

Pixelshot and Isometric Renders are available in both the ordinary pack and Replay Studio. Vanilla F2 screenshots remain unchanged. Fresh-install defaults are:

| Action | Control |
| --- | --- |
| Pixelshot orthographic camera | F6 |
| Pixelshot camera configuration | Shift+F6 |
| Pixelshot high-resolution screenshot | Mod+F6 |
| Isometric area selection | Apostrophe (`'`) |
| Pixelshot panorama / preset cycling | Unassigned; bind deliberately in Controls |

**Mod** is Command on macOS and Control on Windows/Linux. Veil’s developer editor uses Shift+F12, leaving F6 for capture and bare F12 for Wayfinder. Compat’s default-on `veil.keybinding_modifiers` adaptation makes Veil require the assigned modifier; changing the Controls label alone does not fix Veil’s original raw-input handler. These defaults retain Keybind Atlas F7, Iris reload F8, Punchy settings F9, CMDCam playback F10, and the creative-toolbar C binding. Existing installations keep their saved controls: use Options → Controls to assign the capture keys and move Veil from F6 to Shift+F12 if those defaults are absent. An ordinary pack update does not overwrite saved keybindings.

Pixelshot starts with 3840 × 2160 screenshots, tiled rendering off, and 1024-pixel panorama tiles. Its generated `config/pixelshot-client.toml` is a seed, so later camera/export preferences stay local. While its orthographic camera is active, arrow keys rotate it, Page Up zooms in, and Page Down zooms out. The zoom remap avoids Jade’s bracket/backslash actions. Keep one camera controller active at a time; leave Pixelshot's camera before returning to Moves, CMDCam, or replay camera work. Higher image sizes and tiled rendering can consume substantial memory or stall rendering; start with a modest image before increasing them.

For Isometric Renders, select the area's two corners with the selection key, then use `/isorender area`; sneaking while selecting clears the selection. Use `/isorender` completion for block, item, entity, player, and tooltip modes. Its render screen owns scale, angle, output, and animation settings. **Open Folder** finds the output; the default location is the game's `renders/` directory. Ordinary image export needs no encoder. Animated conversion invokes `ffmpeg` from the game's process environment; an AnalogLib-managed executable is not automatically on that path.

Isometric Renders keeps render choices in its render screen; no global configuration file was produced during the startup check. Start a first render with shaders off, then compare the intended shader, moving construct, or replay. The [capture checks](../development/verification.md#capture-tools-intake) cover loading and registered controls, not rendered output.

## Live camera paths

Fresh installations receive the camera controls below. **Mod** means the native primary modifier: Command on macOS, Control on Windows/Linux. Function keys may need Fn. Existing installations retain their saved assignments; review **Options → Controls → CMDCam** after an update. Its client configuration loads on world entry; that is not evidence it resets saved keybindings.

| Action | Default |
| --- | --- |
| Moves orbit / custom camera / editor | U (custom camera active) / Mod+U / Shift+U |
| Roll left / right / reset | Mod+Left / Mod+Right / Mod+Down |
| Zoom in / out / reset | Mod+= / Mod+− / Mod+Up |
| Add path point | Mod+Enter |
| Play or stop path | F10 |
| Clear path points | Mod+Backspace |
| Flashback markers 1–4 | Mod+Home / Mod+End / Mod+Page Up / Mod+Page Down |

Clear points deliberately: that shortcut clears the current path. Exit Moves orbit/custom camera before starting a CMDCam path; automatic handoff is not established. Flashback recording still starts and finishes through its native pause-menu controls. Home/End/Page keys may live on Fn+arrows on a compact keyboard; rebind through Controls if the hardware or OS captures them.

Create a basic path:

1. Run `/cam clear` to clear the current camera path.
2. Move to the first viewpoint, aim the camera and run `/cam add`.
3. Move to another viewpoint and run `/cam add` again. Add further points as needed.
4. Run `/cam start 10s` to play the path. Run `/cam stop` to stop it.
5. Save a reusable path with `/cam save <name>` and restore it with `/cam load <name>`.

The initial mode is `outside`, so the player remains available as the actor while the camera follows its path. Use `/cam mode default` for the other native mode. `/cam target` controls where the camera looks; `/cam follow` controls what it follows. Start with ordinary world positions before testing tracking aboard moving ships.

Flashback's replay editor has its own camera paths. Camera-path interchange and simultaneous control by Flashback and CMDCam are not established; give one controller ownership of each shot. CMDCam alone does not export video.

## Project files and compatibility

Personal preferences live in `config/flashback/flashback.json` and `config/cmdcam-client.json`. They are seeded on first installation and retained during updates. Recording files, editor state, camera scenes, exports and DH databases belong to the installation; keep them out of pack overrides and Git. Preserve the exact mods, resource selections and applicable DH cache with a filming project. Flashback's DH integration references existing local databases rather than packaging all distant scenery into the replay.

The upstream Sable adapter targets ship recording, reconstruction, passengers and seeking. This does not establish complete support for every moving contraption, archived SSRD ship, modded interaction or player animation. Flashback's 1.21.1 line also removed its dedicated Iris first-person hand integration. Check hands, transparent items and shader effects before committing a shot. The current verification scope belongs to the [maintenance guide](../development/patches.md#filming-tools).

Motion Capture, Lumiera, BBS, Punchy! Studio, additional posers and dynamic studio lighting are not installed.
