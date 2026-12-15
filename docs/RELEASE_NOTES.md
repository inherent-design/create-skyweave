# Create: Skyweave 0.32.3

## Visuals and animation

- Remove Punchy, PunchyMoves, Fluid & Foolish, and Punched Backpacks from the default pack. Keep Fancy World Animations, Amendments, and native mod models and animations.
- Remove Refined Tools, Refined Torches, Refined Buckets and its Create addon, Just 3D Potions, Artifacts 3D, Ray’s 3D Rails, 3D Crops, 3D Sugar Cane, and Fresh Flower Pots. Remove their associated donor geometry, item fittings, and visual patches, including the elective nautilus and plant models.
- Keep Additional Placements, Offgrid, Simple 3D Iron Bars and its relevant patches, Ray’s 3D Ladders, and Luminous Lanterns. Swinging Lanterns retains lantern and chain motion; Minecraft supplies the ceiling-chain model. The current lantern/chain scene passed owner review.
- Preserve the former animation/3D selection on the `punched-3D` branch for possible future use. It is not a maintained optional edition or part of this release.

## Compatibility and startup

- Update Lootr: Styled to 0.6.1. It reconciles settings with the completed initial resource publication instead of requesting an unconditional second startup reload. A first installation may still need one corrective pass; explicit Reload/Retry remains available.
- The reviewed full-pack launch recorded one initial resource reload. Earlier matched measurements showed reduced startup work and an 8192 × 4096 block atlas after the visual cuts, but overlapping resident-memory measurements do not establish a lower RAM requirement. The client heap cap remains 12 GiB.
- Keep public Skyweave: Compatibility Patches 0.53.1 and Empack 0.8.11-beta.1. No new Compat release or prison/world-runtime development is included.

## Updating

- Update using the complete client/server exports. Stop the game first, preserve worlds and local Java/settings, and remove retired external resource-pack entries from an existing client’s saved selection while retaining its other choices and order. Fresh installations use the updated defaults.
- No world reset is required. Additional Placements remains enabled; this release does not complete the open construction qualification.
- The lantern review used a dedicated singleplayer scene. It does not establish all shader, moving-ship, or multiplayer fitting combinations.
