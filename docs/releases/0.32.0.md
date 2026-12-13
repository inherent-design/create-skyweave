# Create: Skyweave 0.32.0

## Equipment, interaction, and building

- Adopt Compat 0.53.0. Failed Carry On stacking retains the original carried entity when native spawning or mounting refuses. A player carrying an entity stack receives the native passenger update as well as nearby observers, preventing the reproduced detached view.
- Render Linear Bearing’s slippery Copycat with its copied material’s layers, including transparent glass. Friction, stored materials, and native server decisions remain unchanged.
- Update Parachutist to 1.2.0. Retain Body-slot wingsuits, supported backpack deployment, canopy assemblies, and responsive deployment. Existing component-bearing equipment was checked across the update; legacy Chest/Back canopies remain stored and inactive.

## Rendering and dependency updates

- Update Separate Sable Render Distance to 2.1.1-beta, Colorwheel to 1.3.3, LambDynamicLights to 4.8.12, and Outline Effects to 2.3.3. SSRD’s native code now owns its Distant Horizons projection; the remaining Compat distance, construct, and lifecycle repairs stay independent.
- Update Ponder to 1.0.92 and FTB Library/FTB Quests to 2101.1.41. Preserve the current quest definitions, team state, native rewards, and existing quest/menu repairs.
- Keep the three authored shader chains and their existing quality policy. The selected generated Complementary/Euphoria filename now matches the shipped Euphoria 1.11.7 recipe and preset. Other shader choices and player-owned options remain independent.
- Broaden only the reviewed stable runtime admission families, with per-feature prerequisites and safe inactive behavior. Exact pack selections and build pins remain separate; an admitted future version is not a tested release.

## Update instructions and limits

- Update clients and servers together. Preserve worlds, generation settings, progress, stored items, LODs, player preferences, and access lists. This release requires no world reset and does not include prison MVP or private world-runtime work.
- Native controls cover the selected Carry On custody/attachment roles, Parachutist migration/landing, representative copied-material and CT paths, machinery return, and affected shader/UI actions. Separate client-role controls are not simultaneous authenticated two-client testing; fine animation fitting and broader performance/GPU qualification remain deferred.
- SSRD’s partial shader support still allows reproduced chest/smoke visibility through an opaque wall. This release does not claim that issue or temporal zoom flicker is repaired.
- Adopt public Empack 0.8.10-beta.6 and its complete matching bootstrap/launcher commands. The upstream hotfix addresses Windows Prism Java-path binding, argument preservation, and launcher progress. After managed preparation updates its Java command, a Windows instance can request one relaunch; later Java changes can request another. The upstream automated Windows process checks are distinct from a new friend’s-host or desktop game qualification, and the original cache-move OS cause remains unknown.
- Refurbished Furniture restrictions and deferred replacement recipes remain as shipped. The selected swimming settings keep surface swimming and depth-gated water jumping disabled; the retained auto-float preference is inactive with surface swimming disabled.
