# Create: Skyweave 0.34.0

This alpha release introduces the spatial Prison, Axiom controls, public re:form 0.9 consumers, and the reviewed provider upgrades. It uses Skyweave: Compatibility Patches 0.55.0 with bundled Prison 0.2.0. Private world-runtime and standalone Skyweave development remain excluded.

## Prison and building

- Select the shared `spatial_labyrinth`: cells, corridors, monumental halls, galleries, bridges, stairs, and personal return-node testing. The old template yard and WFC authoring experiment are removed.
- Keep operator entry and guarded return travel. Natural entrances, earned progression, final effects, and future architectural work remain unfinished.
- Include Axiom 6.2.1 without automatic Creative switching. Tap Right Shift alone for the editor; hold Left Shift + Left Alt for builder/context. Other keys or mouse actions cancel the solo modifier tap.

## Controls and client defaults

- Suppress Axiom onboarding and Effortless Building's per-world welcome while preserving their optional switches and native Off behavior. Quiet Analog's welcome/dependency notices and IPN's update notice.
- Disable Additional Placements' login hint and placement highlight by default; placement mechanics remain enabled. These are seeded player preferences, so an existing client keeps its saved settings unless changed deliberately.
- Preserve GUI scale 5, Wayfinder Mod+X, Effortless Left Alt, and player-owned bindings.

## Compatibility and dependencies

- Adopt public re:form 0.9.0, Cooking: The Book 0.3.0, and Lootr: Styled 0.6.3. Keep native mod → host → feature settings navigation and existing document/save ownership.
- Update Flashback NeoForge Fixed to 1.0.26 with core Flashback 0.39.10. Its native keyframe history fix replaces the duplicate Compat hook; independent sound and experimental action features retain their own switches. The separate Replay programme remains paused.
- Update Veil 4.6.0, Sodium 0.8.15, and Sodium Extra 0.9.7 together. Veil owns the fluid-normal correction; Compat retains its independently required framebuffer restoration.
- Adapt Fancy World Animations 1.3.17 to its current distance and cauldron model APIs. Create: Redstone Link GUI 1.9.3 owns break-event posting; Compat retains permission, captured-target, Sable frame, and zero-range protection.
- Include the other reviewed updates listed in [Included content](MODLIST.md), including Fresh Animations: Details 2.4.2, Swinging Lanterns 2.1.5, SWAY 2.5.0, REMI 4.10.0, and Hands-On Furniture 1.4.0.
- Keep Dynamic Waters 13.1.0, Starcatcher 4.4, Hands-On Fishing 1.1.4, Minecraft 1.21.1, and NeoForge 21.1.265. The removed Punchy/Moves/Fluid & Foolish stack stays excluded.

## Updating and verification

- Close the client/server before installing the complete export. Preserve personal worlds, LODs, preferences, and access lists. No automatic world conversion or regeneration is performed.
- Required local Compat checks pass with 946 Core and 28 Prison tests, plus 54 tooling tests. The 347 pack tests pass. DEV history persistence and arranged spatial views pass at their recorded scope; broader replay, multiplayer, visual, and performance coverage remains separate.
- The old prototype2 wall observation is historical and unconfirmed on the current generator. This release makes no claim that every optical artifact or future Prison feature is resolved.
