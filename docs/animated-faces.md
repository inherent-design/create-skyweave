# Animated faces and your skin

Punchy! Moves draws blinking eyes and facial expressions in third person. It includes Punchy! Expressions, so you do not need another face mod or animation pack. Try your normal skin first: the face finder can identify its eyes automatically. See the [upstream overview](https://wiki.punchymod.com/moves/faces).

## Check your existing skin

1. Join a world and switch to a front third-person view.
2. Open the Punchy menu with **F9**, then choose **Face** under Punchy Moves. Existing installations may retain another binding; check [the pack controls](movement-combat.md).
3. Open **Face editor**. On **Marks**, inspect the highlighted eyes, pupils, and brows. Use the preview to check blinking and looking in both directions.
4. If the result fits your skin, keep it. A separate eye-enabled skin is unnecessary.

If a hat, mask, or hair covers the eyes, check the editor's **Hat layer** option before marking anything. For a skin without eyebrows, turn off **Brows** if expressions deform the eyes undesirably. These controls are described in the [upstream face editor guide](https://wiki.punchymod.com/moves/faces/face-editor).

## Correct eyes that were not found

Keep a copy of your original skin. A normal **64 × 64 PNG** is a straightforward starting point. Eye marks identify existing artwork; they do not paint eyes onto an eyeless skin.

In **Marks**, use **Eye** for the eye area, **Pupil** for the pupils, and **Brow** only where your skin has brows. Click individual pixels; use **Erase** to correct a mark. Check the preview and the **Test** tab before closing the editor. Marks save as you edit.

Those corrections are local to your installation and that skin. To carry them with the skin, choose **Export skin**, then find the new `<skin>_with_face.png` in your instance's `config/punchy_moves/faces` folder. Upload that exported copy through your usual skin-management service. Exporting alone does not change your account's skin. The [upstream marker guide](https://wiki.punchymod.com/moves/faces/face-marker) explains this distinction and the supported image sizes.

## What other players see

Your client animates the faces it sees. Another player needs Moves on their own client to see your animated face. Exported eye marks help their client read your skin, while local mark files remain on your computer. Players without Moves see the ordinary skin.

After uploading an exported skin, wait for it to appear in game. Back up your local marks before using **Reset to found** to check the reading embedded in the skin itself; that control removes your local corrections. Do not resize, recolor, or clean unused pixels in the exported PNG afterward, because that can remove its marker. See [checking an exported skin](https://wiki.punchymod.com/moves/faces/face-marker#check-what-other-players-will-see).

## Keep your original face if you prefer

Turn **Faces** off in the Face tab to keep skins unanimated on your screen. You can also adjust individual reaction switches there. A reaction selected in the editor's Test tab is a preview, not proof that the same reaction is correct during gameplay. Face settings are preferences; they do not change fall damage or equipment protection.
