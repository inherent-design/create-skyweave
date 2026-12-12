# Create: Skyweave 0.31.0

## Furniture and gameplay

- Retain Refurbished Furniture’s passive furniture, storage, trampoline, and toilet flushing. Mailboxes and post boxes retain decorative/storage use with a zero mail queue; sinks, basins, baths, and toilets no longer supply free water.
- Disable Refurbished Furniture’s generators and powered consumers, including refrigerators/freezers, lights, lamps, switches, fans, appliances, and electronics. Disable its food line, grill, frying pan, cutting boards, knife, and television remote in favor of the pack’s selected systems.
- Remove the construction workbench and all of its recipes, plus the mod’s processing/station recipes. Retained furniture can therefore lack an acquisition recipe. Replacement recipes and Create-based progression are deferred; no replacement recipes ship in this release.
- Keep registered identities and stored inventories intact. The content policy hides retired entries from creative/EMI lists and blocks their use, placement, processing, and electricity behavior while preserving access to stored contents. EMI retains 23 furniture groups.

## Compatibility and configuration

- Adopt public Skyweave: Compatibility Patches 0.52.0 in the playable pack, Replay Studio, and Shader Lab. The Refurbished Furniture content policy defaults on; an explicit optional-feature opt-out remains authoritative, and unsupported provider versions leave this adapter inactive.
- Distribute Refurbished Furniture’s synchronized server configuration on both client and server. Preserve native normalization for Rope Connector, Propulsion, and Hostile Skies so ordinary startup/save cycles do not produce recurring managed-file conflicts.
- Keep Create: Power Grid independent. This release disables Crayfish electricity rather than introducing a power bridge.

## Update instructions and verification

- Update client and server together with the matching public Compat build. Preserve worlds, player progress, preferences, stored items, LODs, and backups. No world reset or generation migration is required.
- The existing local DEV client passed launch, normal exit, and reboot; the existing DEV server passed two starts, world saves, and stops. The selected managed configuration files remained stable through both cycles. Automated adapter, data, side-placement, and packaging checks also passed.
- Broader gameplay, automation, recovery, balance, and recipe redesign remain playtest/review work. Held dependency upgrades and pending content additions remain outside this release.
