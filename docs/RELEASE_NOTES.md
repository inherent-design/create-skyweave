# Create: Skyweave 0.28.0

## Compatibility and dependencies

- Update Distant Horizons from 3.3.3 to 3.4.0 and remove DH Polygon Fix, whose polygon-query repair is included upstream.
- Update Skyweave: Compatibility Patches to public 0.49.0. Its DH adaptations admit stable 3.4.x, preserve terrain/resource/request lifetimes, adapt SSRD 1.8.8 projection, and prevent unsupported macOS generic effects from disabling distant terrain.
- Update re:form from 0.6.0 to public 0.6.1. Runtime classes are unchanged; loader metadata and the logo are updated. Lootr: Styled 0.4.0 and Cookery: Stock-Aid 0.1.0 retain their stable re:form 0.6 admission.
- Align Shader Lab’s runner and Replay Studio with the playable public cohort. Other dependency selections and shader recipes remain unchanged.

## Controls and settings

- Veil’s developer editor requires its assigned Shift modifier on Shift+F12, leaving bare F12 for Wayfinder. Compat’s optional modifier repair also covers mouse bindings and respects native binding priority.
- Seed DH’s schema-6 configuration with the pack’s retained choices and native block-model defaults. Existing player controls and unrelated settings remain theirs.

## Update instructions

- Update client and server together. Remove the old exact-3.3.3 Polygon Fix addon; do not install it with DH 3.4.
- DH may reset old settings and regenerate detailed LODs. This update accepts that behavior and needs no Minecraft world reset or pregeneration. Preserve player data and installation identities.
- New installations use the authored shortcuts. Existing installations retain saved controls; check Veil’s Shift+F12 assignment if it was previously bound elsewhere.

## Verification limits

Release checks and their exact scope are recorded in the [verification guide](development/verification.md). Producer DH controls do not establish complete Iris/shader, replay, multiplayer, or performance acceptance for the full pack. The experimental DH shadow renderer and Dynamic Waters work are not part of this release.
