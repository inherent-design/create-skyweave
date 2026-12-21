# Create: Skyweave 0.36.0

This alpha adds Bits ’n’ Tracks Community Edition and SubElevators, updates Cooking: The Book, and uses public Skyweave: Compatibility Patches 0.57.0. The existing spatial Prison and generation settings are unchanged.

## Construction and travel

- Add Bits ’n’ Tracks Community Edition 3.1.0 on client and server. Keep native materials, force, stress, and tool behavior; hide its team heads and duplicate Aeronautics creative tab. Paid suspension and belt-loop placement, recovery, and save/reopen were exercised in the existing Debug World. Related cogs and vehicle tracks join their existing item groups; optional tool shortcuts stay unbound.
- Add SubElevators 1.0.0 on client and server. Its zinc pulleys build a Sable cabin controlled through Create's Contraption Controls. Compat refuses unloaded floor requests without generating/loading their destination, while preserving native loaded-floor and projected-reach checks. The scoped trial covered cabin travel, rider use, and save/reopen; this is an alternative mechanism, not a claimed fix for ordinary Create rope-pulley jitter.

## Controls and interface

- Restrict Axiom Undo/Redo shortcuts to its active Right Shift editor. Its polling, permissions, history, and other actions remain native. Effortless Building keeps Mod+Z/Y for its separate world history.
- Unbind Axiom's world Replace Mode shortcut so recipe R remains available. Replace Mode remains accessible through Axiom's menu; editor-local shortcuts are unchanged.
- Update Cooking: The Book to public 0.3.2, retaining its existing book data and percentage settings with the smaller book, larger tray, and separated controls.

## Updating

Stop both sides and install the matching complete exports. Preserve worlds, LODs, preferences, and access lists; no world conversion or regeneration is needed. The catwalk bridge still requires Compat, Create, Create Deco, Design n' Decor, and their dependencies for affected saves, as described in the preceding release.

Key defaults are seeded: existing players can unbind Axiom Replace Mode in Controls without resetting other choices. A local DEV keybind reset is a separately requested operation, not an automatic release-wide reset. MCPFabric remains an undistributed DEV-only tool.

The Axiom history change was reviewed through source implementation and exact provider consumers; no new gameplay/input run was selected. Earlier addon native results retain their recorded candidate artifacts and bounded scope. Hosted source/build and export checks do not establish every multiplayer, rendering, or physical keyboard combination. Existing dependency holds and the removed animation stack remain unchanged.
