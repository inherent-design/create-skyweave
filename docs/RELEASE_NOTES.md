# Create: Skyweave 0.32.1

## Building

- Remove Clutter No More 3.1.5 and its pack shape maps, conversion exclusions, and default shape-chooser binding. Ordinary native recipes and material costs replace CNM's global shape-conversion economy.
- Add Additional Placements 3.0.1 on clients and servers while retaining Offgrid 1.0.7. It extends ordinary block placement, including vertical slabs and rotated stairs, without introducing a new EMI group. Its placement-toggle shortcut is unbound by default; existing player preferences remain local.
- Preserve public Compat 0.53.0 and all other dependency selections. Optional CNM adaptations remain available in Compat for independent users and stay inactive when CNM is absent.

## Update instructions and limits

- Update clients and servers together. Back up affected worlds before opening them: removing CNM does not convert its saved blocks or items into Additional Placements equivalents. Opening an affected save without CNM can discard that content; reconcile it first or explicitly accept its loss.
- The DEV server reached ready state with the selected dependency set. Existing CNM spruce-step substitutions were observed and their removal was explicitly accepted for that local playtest; this does not authorize content loss for other worlds.
- Additional Placements' selected artifact and Offgrid's existing adapter were reviewed. Native placement, drops, mixed slabs, schematics, moving frames, shaders, and broad Copycat coverage remain playtest/qualification work. Construction intent #7 remains open.
- This release contains no prison MVP, private world-runtime changes, or new Compat release. Existing Refurbished Furniture restrictions, shader recipes, and swimming settings remain in effect.
