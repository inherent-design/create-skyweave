# EMI catalog families

Reliable EMI supplies the expandable “+” groups in the recipe viewer. Skyweave’s reviewed families organize related building forms and furniture finishes; they do not change recipes, ingredients, CNM shape units, or functional behavior. Native member names, components, recipes, and uses remain authoritative.

## Source and ownership

Edit `authoring/emi-groups.json`. Each family has a stable path ID, readable label, and 2–64 explicit member IDs. `scripts/emi_groups.py` emits finite exact-ID native REMI regex groups and English translations into Skyweave: Visual Patches through `scripts/build-visual-patches.py`. These are client resources; no common gameplay tags or executable REMI dependency are introduced. Unknown optional providers have no matching stacks. Native zero/one-member handling remains intact.

Use the complete current native index when reviewing coverage, including hidden flags, component-bearing stacks, provider item names, and existing group ownership. Registry or model names alone are discovery leads. Preserve useful native groups for vanilla palettes, ingredients, tools, Create casings, and similar roles rather than replacing them indiscriminately.

Choose the family axis that helps a player build with the set. Macaw’s opening styles pair doors with matching trapdoors; window construction finishes keep their related shapes together, reconciling native “plank/planks” and “log/stem” spellings. Bridge kits keep deck, support, stair, rail, and rope counterparts together by material. Paving patterns include their available matching shapes across finishes. Stair, fence, and wall families retain recognizable architectural forms across materials. Different security, lighting, tooling, and base-entry roles stay distinct.

Create Deco masonry sets combine one brick palette’s finishes and shapes; metal catwalk, railing, support, window, and lamp roles remain recognizable. DnD Decor keeps stone building sets, metal roles, and colored mechanism counterparts distinct. Refurbished, Cookery, Tavern, and Interiors families follow furnishing roles and native finish palettes. Ultramarine roofing groups matching tiles, edges, and ridge parts by finish, with separate painted architectural motifs, furnishings, and decorative collections. Vibrant Vaults, Simulated’s visual color peers, Bells & Whistles, and stone-lantern components retain their different roles. Rechiseled and Rechiseled: Create keep their native recipe-defined base-material and ordinary/connecting families. A browsing family does not imply recipe or transfer equivalence.

Native REMI assigns each stack to one effective family; it is not a nested material × shape × style browser. Choose one primary axis for each set, and retain native name/mod/material search as the other route to its members. Do not create overlapping competing pack groups to fake multiple placement.

Avoid arbitrary alphabetical or numeric splits. A changed spelling, size suffix, or slab/stair/wall suffix must not silently scatter a matching set. Review the provider’s actual names, models, and roles; prefer a coherent construction finish or pattern when grouping by individual shape would fragment it. Conversely, leave a unique mechanism or workstation accessible rather than hiding it in decorative furniture. Large families need a clear common purpose and a readable representative, not simply the same mod author.

Pack groups use priority `100`, ahead of default-priority built-ins, because native REMI assigns each stack to the first matching group. Unclaimed members retain their native group. Explicit user disable choices remain native; this resource pack does not replace configuration or creator files. User-authored overlapping families need a higher priority number to take precedence, or a native disable/priority override for the pack group. Inspect existing choices before adoption. Current REMI configuration is under `config/remi`; legacy `emixx` files may still be read. Do not delete them or silently rewrite personal groups. Workstation and favorites grouping defaults remain unchanged.

## Adding or changing a family

1. Inspect exact provider registrations, item names, effective item tags, hidden/generated/component entries, native groups, and actual index settings. A block tag or model filename is not proof of an item’s EMI membership.
2. Choose a browsing concern and concrete members/exclusions. Preserve functional forms and meaningful material distinctions. Use the existing family ID for a compatible change, and avoid duplicate ownership across pack families. Keep the label and icon/representative member recognizable in the native UI.
3. Check native group overlap and configuration priority, optional-provider behavior, zero/one-member results, and existing user choices. Exact finite membership prevents an incidental future suffix match from silently adopting a new block.
4. Generate Visual Patches with its owning builder and run `python3 -m unittest discover -s tests -p 'test_emi_groups.py'`. Review resolved member IDs, unexpected omissions, and relevant native index counts.
5. Use the existing bench for a compact baseline → changed sweep. Exercise name/mod/color/material search, expansion/collapse, member tooltip/components, recipes/uses, and affected transfer, favorites, drag, and permitted cheat contexts. Validate original/changed and native OFF/missing-member behavior, plus the reload/cache boundary changed. Record actual scope; parsing and catalog counts alone are not UI acceptance.

Regenerate through the visual builder rather than editing its ZIP. Keep current source inputs, membership checks, and executed evidence separate. Client resource presence without REMI is harmless; it does not establish behavior with an unsupported REMI version.

## Recipe viewer visibility

Distraction Free Recipes (DFR) controls when the recipe viewer’s item list appears. The pack enables hiding the list until a search, keeps the search hint and visibility toggle button, and leaves reduced search-box opacity off. Reliable EMI’s families organize the entries inside that list; their membership and recipe semantics remain independent.

DFR 2.0 is standalone, so TxniLib is no longer selected. Preferences now live in `config/distraction_free_recipes.json` as a client seed. The new native reader does not import the old TOML file. When upgrading an installation with customized settings, preserve any existing new JSON file; otherwise carry the four old values across before launch: `Enable Distraction-Free Mode` → `enabled`, `Lower Opacity ?` → `lowerOpacity`, `Show Help Text` → `showText`, and `Show Toggle Button` → `showToggleButton`. Retiring the old pack seed does not authorize deleting a player’s old configuration or overwriting their preferences. The authored JSON retains the previous pack defaults.
