# Create: Skyweave 0.25.0

## Equipment and gameplay

- Replace Reliable Gliders with Parachutist 1.1.0 and Skyweave: Compatibility Patches 0.46.0. Wingsuits and combined rigs use Body, backpacks use Back, and chest armor remains independent.
- Add dyeable Canopy Assemblies, reversible wingsuit-rig crafting, and a removable Traveler's Backpack canopy upgrade. Names, colors, patterns, and components remain attached to their native equipment.
- Deploy the selected canopy with H, with no deployment delay. A worn rig takes priority over the backpack upgrade for that deployment. Sneak+Use deployment and standalone canopy equipment are disabled. Native canopy protection remains; there is no additional custom safe-landing system.
- Move the fresh-install Accessories screen default from H to Y. Existing custom bindings remain player-owned and need deliberate reconciliation.
- Disable the Red Bull drink and its acquisition routes. Retire Reliable Gliders recipes, dedicated slot data, and quest requirements; the travel quests now accept the selected wingsuits.
- Retain Chalk 2.0.4, Offgrid 1.0.7, Iris Search 1.8.4, and Flyspeed 1.0.3. Chalk's minor sneak-toggle issue remains deferred.

## Sound and visuals

- Reduce Subtle Effects heartbeat frequency from every 3 seconds to every 10 seconds, or every 5 seconds at critical health. Increase hunger-growling intervals from 15 to 30 seconds. Activation thresholds and volume remain unchanged.
- Supply neutral and natively tinted square Canopy Assembly icons through a client-only pack admitted by the equipment feature.
- Retain the selected public shader recipes and update the graphics guide's Complementary/Euphoria version table. Experimental VFX work remains separate and is not included.

## Compatibility and dependencies

- Update Compat from public 0.45.0 to public 0.46.0 across the root pack, shader-lab, and ordinary Replay Studio selection. Retain public re:form 0.4.0 and Lootr: Styled 0.2.0.
- Package the qualified conditional equipment, drink-policy, and icon bundles through their owning generator. Keep independent feature opt-outs and matching resource admission.
- Preserve the ordinary Studio dependency projection fix and shared Connector alias handling. No experimental shader/replay controls are promoted into this release.

## Updating existing worlds and settings

- Stop the client and server before updating, and preserve the old installation and a world backup. Reliable Gliders items must be recovered or removed before loading a save without their provider. This release does not automatically convert every saved glider, container, grave, or other nested item store.
- For the owner's local server, a separately recorded migration replaces only equipped Reliable Gliders items for the two players with Canopy Assemblies in ordinary inventory. This is a local operation, not a universal release migration.
- Preserve worlds, generation identity, LODs, host settings, access lists, and explicit feature opt-outs. No world reset is required. Existing sound and keybinding preferences are seeds; new defaults do not silently overwrite them.

## Verification boundaries

- Compat's public 0.46.0 handoff retains its exact equipment, recipe, quest, input, model, and lifecycle qualification. Current pack checks additionally cover generated resources, selected dependencies, clean shipping-source tests, and distribution identities.
- The broader animation audit, FWA/Amendments/Supplementaries compatibility proposals, and experimental VFX remain separate work. No complete renderer, gameplay, or performance qualification is implied.
