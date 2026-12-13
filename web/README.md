# Create: Skyweave Atlas

Browse captured items, recipes, and acquisition routes, then review or author the pack's source. The Atlas distinguishes recorded game data from authored assumptions; a possible route is not proof of a playable production chain.

## Open the local workspace

From the pack repository root, use the Node version in `web/.node-version` and pnpm version in `web/package.json`:

```sh
cd web
pnpm install --frozen-lockfile
pnpm dev
```

Open <http://127.0.0.1:4321>. An existing local snapshot supplies the item map; a fresh checkout shows an empty map until you [configure and capture game data](../docs/developers/web/setup.md). [Resource-pack reviews](http://127.0.0.1:4321/resourcepacks) use checked-in research and work without a game snapshot.

## Browse, edit, and check

Start in **Item map** to inspect an item and its acquisition evidence. **Pack authoring** edits quests, configuration rationale, and resource sources; **Resource packs** compares the retained research and captures. The [usage guide](../docs/developers/web/usage.md) explains these controls and their limits.

Saving source, generating pack files, refreshing captured data, and installing a pack are separate actions. Editing requires the local development server; a static build supports browsing. The Atlas uses named workspace operations and revision checks to retain drafts and report partial results, and it does not synchronize a playing instance implicitly.

## Develop the Atlas

- [Setup and checks](../docs/developers/web/setup.md): toolchain, local inputs, capture commands, and verification.
- [Data pipeline](../docs/developers/web/data.md): captured evidence, authored domains, and generated projections.
- [Workspace service](../docs/developers/web/workspace.md): operations, publication, retention, and transport contracts.
- [Authoring](../docs/developers/web/authoring.md) and [resource tools](../docs/developers/web/models.md): editor behavior and supported outputs.
- [Verification](../docs/developers/web/verification.md): executed checks and remaining limits.

Astro serves the pages, React supplies interactive workbenches, and the local workspace service coordinates source operations and jobs. CLI and browser consumers share that service; static exports contain only admitted public projections. The [developer index](../docs/developers/web/README.md) links the remaining design references.

## Distribution and license

The Atlas is an internal, loopback workspace and is not deployed. Original project code and documentation use [Apache-2.0](../LICENSE); [NOTICE](../NOTICE) preserves third-party exclusions. Extracted game assets retain upstream terms and stay out of version control; review content and access policy separately before any deployment.
