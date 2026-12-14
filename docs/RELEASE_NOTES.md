# Create: Skyweave 0.32.2

## Compatibility and memory

- Update Skyweave: Compatibility Patches to 0.53.1. Exposure releases its repository and frame history after its server stops; Grapple/Sable and Copycats stop retaining closed worlds or servers through their inspected static references. Active tracking and normal Exposure saving remain unchanged.
- Reuse the current climate sample for the cave projection’s surface fallback, avoiding a second identical sample without changing sampled results or saved generation identity.
- Keep ModernFix dynamic resources disabled. The Additional Placements experiment did not show a repeatable benefit in matched measurements and is not included; Punchy remains unchanged. These repairs do not establish complete retention removal or a lower heap requirement.

## Launcher and build tools

- Adopt Empack 0.8.11-beta.1 coherently across the engine, bootstrap, commands, and all distributions. It preserves ordinary Prism UI settings and includes the Windows Java-path and argument fixes. A managed Windows command repair can require one explicit relaunch.
- Share preparation between local builds, CI, and Replay Studio. Keep developer input provenance outside shipping visual assets; runtime resources, credits, and licenses retain their existing roles.
- Extract the optional Atlas application into its own local repository. Building the pack or formatting its documentation no longer requires Atlas; no Atlas deployment is part of this release.

## Update instructions and limits

- Update clients and servers together using complete current exports. Preserve worlds, local Java/heap preferences, and other seeded settings. This release does not require a world reset.
- The default client heap remains capped at 12 GiB. Reserve additional system memory for graphics, the operating system, and other applications; the heap cap is not a physical-memory minimum.
- Controlled DEV tests covered startup, two singleplayer save/reopen/exit sessions, Exposure data persistence, the affected lifetime references, sampled climate equivalence, and normal application closure. Windows graphical launch, representative custom-model coverage for ModernFix, and full memory-retention attribution remain unclaimed.
- Unpublished prison and world-runtime development is excluded. Additional Placements/Offgrid and construction qualification remain at their existing scope; this release does not complete the open construction review.
