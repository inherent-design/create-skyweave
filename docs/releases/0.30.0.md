# Create: Skyweave 0.30.0

## Fishing and cooking

- Add Hands-On Fishing 1.1.4, Hands-On Furniture 1.3.1, Starcatcher 4.4, Tide 2.1.1, and wd’s Selling Bin 2.0. Retain native catching, challenge, processing, and reward ownership; Starcatcher 5 is not included.
- Add coherent physical fish length and mass, specimen identity through supported release and recapture, per-species size rank, catch feedback, and a searchable collection screen. The Giant band describes relative specimen size, not a new catch chance. Existing items and unknown future specimen data retain their custody rules.
- Replace Cookery: Stock-Aid with public Cooking: The Book 0.2.1 and select Diegesis beta.25. Existing books retain their identity, contents, and settings. The Compat update also corrects Diegesis’s initial EMF detection timer.

## Construction and inventory

- Add Clutter No More and Ultramarine. Expand EMI’s collapsible groups across related materials, shapes, and styles, including the Macaw families, while retaining access to individual entries.
- Integrate Offgrid, CNM, Copycats, and Effortless Building through the qualified native placement, material, history, modifier, and focus adapters. Keep CNM’s shape chooser on Left Alt and seed Effortless’s radial menu on Mod+Left Alt: Command on macOS, Control on Windows/Linux. Preserve saved bindings.
- Update Distraction Free Recipes to 2.0 and remove its obsolete TxniLib dependency. Update Rope Connector to 0.5.1 and Propulsion to 2.1; retain the configured-range repair and selected processing overrides. Hostile Skies 0.3.0 beta remains configured with automatic raids disabled.

## Visuals and compatibility

- Adopt public Skyweave: Compatibility Patches 0.51.0 and re:form 0.8.0. The compatibility release includes the completed fishing work, construction adapters, selected animation integrations, and the diagnostics metadata repair.
- Add Amendments 2.3.6, Freshly Updated Animations, and Swinging Lanterns 2.1.3, with their selected Moonlight and supporting resources. Remove Redstone Tweaks while preserving the independent lantern geometry and texture inputs.
- Update Lootr: Styled to public 0.6.0, including wider texture coverage, relit pot/shulker trims, and independent pot-artwork Auto/Off behavior. Update the selected EMF, ETF, Skin Layers, and Luminous Lanterns resources; their exact versions remain in the inventory and lock.
- Select Distant Horizons 3.4.1 and Questlog 3.6 with their adapted coverage, lifecycle, journal, and screen-return integration. Keep existing generation identity and the separate FTB quest/team direction.
- Update Euphoria Patches to 1.11.7 and Skyweave’s Complementary integration to 0.4.4. Replay Studio and Shader Lab use the same public Compat runtime as the playable pack. IrisSearch 1.9.0 improves shader-screen search entry and focus behavior.

## Update instructions

- Update client and server together. Preserve worlds, seeds, player/team progress, books, settings, access lists, LOD state, and backups. This release does not require a world reset or authorize rewriting saved generation markers.
- Managed files still use the installer’s edited-file conflict checks. Seeded preferences and deliberate optional-feature opt-outs remain local; restart to apply startup choices. A new seeded keybinding does not overwrite a saved binding.
- Use the matching public Compat build and complete release payload. Do not substitute the earlier private candidate or mix versions between Root, Replay Studio, and Shader Lab.

## Verification and deferred work

The maintained verification guides retain the exact automated checks, native fishing recapture and fresh-reader controls, dedicated startup, renderer/resource work, and their limits. Those controls do not establish every full-pack recipe, natural bite rate, sky/void reachability, balance, remote latency, animation fitting, shader/GPU path, or performance case.

The separate SSRD, Parachutist, Colorwheel, LambDynamicLights, Outline Effects, Ponder, and FTB Library/Quests upgrades remain deferred. Ancient Remnants and the other pending content reviews are not additions in this release. Further fishing UI/UX and post-MVP presentation work remain separate.
