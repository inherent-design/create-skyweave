# Create: Skyweave 0.33.0

This release combines the Prison foundation, the broader item catalog, upkeep, and the lighter DH profile. It requires the verified public Skyweave: Compatibility Patches 0.54.0 artifact; private world-runtime and standalone Skyweave work remain excluded.

## Prison foundation

- Include Skyweave: Prison 0.1.0-dev.2, bundled with Compatibility Patches 0.54.0, and the matching dimension, data, and provisional models.
- The implemented slice is exit-only: operator/test entry, connected generated rooms and courtyards, editable profiles, personal return nodes, guarded travel with ordinary inventory and equipped gear, and normal grave recovery. Use the [foundation operator guide](https://github.com/inherent-design/skyweave-compat/blob/main/docs/prison.md) for commands, recovery, and review.
- Keep the dedicated dimension and saved identities stable. Natural entrances, challenges, local-warp gameplay, finished effects, seamless travel, and vehicle transport remain later work. Do not interpret this foundation as the complete prison programme.

## Controls and settings

- Organize Compat’s original menu as mod → host → feature, retaining the native search/forms, Preferences/Fixes/Tuning/Shader recipes split, Information, and original document actions. Existing startup keys, owners, drafts, history, and permissions remain unchanged.
- Default Wayfinder to Mod+X and Just Enough Structures to F12. Effortless Building uses plain Left Alt for its radial menu. Existing seeded player bindings remain player-owned during an update.

## Content and inventory

- Add Just Enough Structures 1.3.1, KleeSlabs 21.1.11 with Balm 21.0.68, client Loot Journal 7.1.0 and Fragmentum 5.6.0, and Resource Pack Overrides 21.1.0. Remove Pick Up Notifier.
- Include the Fresh Patch for Variants and Ventures alongside the retained Fresh Animations selection.
- Expand the EMI catalog to 193 pack families covering 9,277 item IDs. Furniture and repeated mechanisms collect by function; architectural materials retain material families. Cooking, fishing acquisition, and propagation keep distinct useful views. Component-bearing variants retain their native data.
- Restore four porcelain tool-type tags without changing tool statistics or recipes.

## Rendering and maintenance

- Use Distant Horizons TWO_BLOCKS horizontal detail, two workers, and 50% duty. Preserve the 256 radius and the existing INTERNAL_SERVER / CHUNKS_ONLY generation plan. These settings are configuration choices, not a measured speedup or lower-memory claim; existing seeded DH preferences are preserved.
- Remove retired animation adapters while retaining Fancy World Animations, Amendments, and native models. Keep Minecraft 1.21.1, NeoForge 21.1.265, re:form 0.8.0, and the existing public world-generation/provider selections.
- Unfinished private world-runtime and standalone Skyweave generation work are excluded.

## Updating and review

- Stop the game before installing the complete export. Preserve worlds, LOD data, player preferences, access lists, and launcher settings. No world reset or automatic regeneration is required by this release.
- If you maintain a copied startup feature file, remove the retired `punchy.*`, `punchy_moves.*`, and `iris.held_materials` keys while preserving your other choices. Unknown retired keys are reported rather than silently accepted.
- Local qualification includes 945 Java tests and 47 tooling tests for Compat, 343 pack tests, packaging/resource checks, derived Studio closure, and the three shader-recipe build/check controls. Review the catalog and Prison foundation in DEV as part of continued playtesting. These checks do not establish a complete GPU, multiplayer, performance, or arbitrary third-party protection matrix.
- The rejected single-page prototype and its framework field-mount failure are excluded from the selected menu. The native mod-first replacement passes its minimum-client edit/save/fresh-launch and layout checks on public re:form 0.8.0; broader owner review remains separate, and the release manifest/checksums identify the actual hosted/public delivery. Historical Prison foundation checks retain their original artifact and scenario limits; the included Prison module is byte-identical to that tested module.
