# Create: Skyweave 0.35.0

This alpha release uses Skyweave: Compatibility Patches 0.56.0. It adds gold/netherite Deco-style construction pieces, repairs Effortless batch placement and Propulsion mixer policy, and keeps clear connected glass visible on the reviewed instanced elevator. The Prison remains the same spatial alpha; future progression and standalone world-runtime work are excluded.

## Building and resources

- Add ten gold/netherite platforms, railings, stairs, supports, and wedges using Deco's native behavior and DnD finishes. All eight old DnD platform acquisition, catalogue, and new-placement paths are retired when the bridge is active. Existing blocks, stored items, recovery, and generic DnD supports remain.
- Correct Effortless Building's batch hit coordinates so AP receives the intended hit at each target. Materials, tool costs, permissions, deliberate orientations, and history remain native.
- Honor Propulsion's disabled mixer setting for already-hot solid and liquid burners. Ordinary boiler heat stays enabled; superheating steam engines remains disabled.
- Add a cohesive construction review district to the existing Debug World authoring tools. `/function debug_world:travel/construction-review` reaches it in an authored Debug World; playable worlds are not regenerated or populated by an update.
- Use cutout rendering only for the binary-alpha clear connected-glass sprite, retaining Fusion connections and Flywheel instancing. Stained and tinted glass keep their blended materials. This addresses the reviewed clear-glass case, not all Mac translucent rendering; button flicker and unspecified furniture arrangements remain unconfirmed.
- Read Parachutist equipment, Red Bull, and assembly-icon policies from their existing conditional packs inside Resource Patches. Remove the three redundant external ZIP transports without changing policy contents or switches.

## Other changes since 0.34.0

- Include Loot Journal on both client and server, matching its native networking contract.
- Retire the selected Refurbished wooden water features, coolers, trampolines, and tables, plus Ultramarine's crate. Keep chairs, stools, cabinets, and baskets. Favor DnD sheet metal and catwalk finishes with Deco placement and railings.
- Keep Axiom operator-only and seed Effortless tool/durability use while preserving existing limits. Disable Amendments' Creative block-shaping and log-rotation actions by default.
- Adopt public re:form 0.9.1 and Cooking: The Book 0.3.1; retain Lootr: Styled 0.6.3. Other dependencies and deliberate holds remain unchanged.

## Updating

Stop the client/server and install the complete matching export. Preserve worlds, LODs, preferences, and access lists. There is no world conversion or regeneration. Existing seeded preferences remain local unless deliberately reconciled; managed policy files update through the installer.

A save opened with the new catwalk bridge enabled requires Compat, Create, Create Deco, Design n' Decor, and their required dependencies on subsequent opens, even before a new catwalk is placed. Current Compat refuses marked saves when that cohort is unavailable or the bridge is Off. Removing Compat or downgrading to code without this guard cannot protect those saved identities; keep the cohort and a backup.

Required source and packaging checks accompany the bounded native placement, payment/recovery, save/reopen, provider-refusal, heat-policy, and clear-glass controls. These checks do not establish every multiplayer arrangement, stained-glass rendering path, or a performance improvement. The removed Punchy/Moves/Fluid & Foolish stack stays excluded; Dynamic Waters 13.1.0, Starcatcher 4.4, and Hands-On Fishing 1.1.4 remain held.
