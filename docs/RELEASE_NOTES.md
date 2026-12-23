# Create: Skyweave 0.38.0

Use a new world for this alpha. Before updating, stop the game and server and back up your worlds, settings, and previous installation together.

## Existing worlds

- Ultramarine 0.7 has been removed. Opening an old save without it can lose blocks, items, and container contents. Keep the previous pack with worlds you want to continue playing. There is no automatic conversion.
- Install the same pack version on client and server. Skyweave: Compatibility Patches 0.59.0 and the updated Resource Patches belong together. Mixing versions can prevent an island world from loading.

## Building and mining

- The pack drops the kiln fix, porcelain tool tags, wooden crate restrictions, and EMI groups that depended on Ultramarine. Remaining individual items are still searchable in EMI.
- Island generation drops the hematite, jade, and magnesite rules. Mining bands and placement counts for the remaining ores are unchanged.
- For playtesting, [Firelands](https://github.com/inherent-design/skyweave-compat/blob/v0.59.0/docs/firelands.md) provides access to Nether materials through a smooth basalt portal. The Nether stays disabled by default.

## Operator tools

- Level 4 operators can run `/skyweave debug atlas` to export a local island survey. Keep the JSON private. It includes the world seed and coordinates.
