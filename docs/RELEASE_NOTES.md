# Create: Skyweave 0.29.0

## Cooking and acquisition

- Update Cookery: Stock-Aid from 0.1.0 to public 0.1.2. **Cooking: The Book** is craftable from one ordinary book and one bowl. An alternative normal wok recipe cooks one book with oil and heat, 200 ticks, and three stirs; sneak-use a kitchen shovel to collect it.
- Add compact normal/flexible wok and stockpot ingredient grids, separate Base and Vessel rows, wrapped suggestions, inline Search, and right-edge actions. Quantity variants share cards while retaining their actual recipe IDs and requirements.
- Show hunger and saturation as two unit icons with exact numeric gains by default. The saved Nutrition numbers option can retain the proportional icon row. Missing ingredients, base/vessel requirements, and food tooltips use the revised layout.
- Preserve existing book identities, contents, favorites, source modes, and settings. Book-acquisition recipes are excluded from meal suggestions and favorites; browsing still does not cook or consume ingredients.

## Repairs and equipment

- Set Easy Anvils' matching-item durability bonus to 25% of maximum durability, added to the two inputs' remaining durability and capped at full. The donor is consumed; material repair quantities remain unchanged.
- Set both repair level fees to zero and retain free renaming. Existing enchantment charges, including the selected book-cost policy, remain in effect.
- Update Skyweave: Compatibility Patches from public 0.49.0 to public 0.49.1 (prerelease). Its independently optional, default-on anvil adaptation retains valid zero-cost durability repairs that the original Easy Anvils guard could clear. Invalid/no-op combinations and paid enchantment transfers retain their rules.
- Fix the selected Accessories/Sodium preview interface mismatch through Compat's optional client adaptation. Producer controls cover both Accessories screens with backpack and lantern previews and returning to inventory. This is not a claim that every inventory or equipment issue is resolved.

## Dependencies and maintenance

- Update re:form from 0.6.1 to public 0.6.2. The selected NeoForge 1.21.1 runtime classes are unchanged; this target receives a loader-version metadata update.
- Align Shader Lab's public Compat runner and derived Replay Studio with the playable pack. Retain the existing renderer betas, Flashback Fixed 1.0.21, Diegesis beta.21, Lootr: Styled 0.4.0, and other dependency selections.
- Add blank Aseprite branding sources and an export/placement guide for pack authors. Existing distributed icons are unchanged.

## Update instructions

- Update client and server together to receive the common anvil behavior and cookbook recipes. Preserve books containing ingredients, worlds, and player settings; no world reset is required.
- Pack-authored Easy Anvils settings remain subject to the installer's edited-file conflict checks. Preserve deliberate opt-outs from optional Compat adaptations; they take effect after restart.
- Existing cookbook preferences are preserved. Select Auto once in an older book if its saved manual source mode should change; Save settings and reopen the book where instructed.

## Verification limits

The [verification guide](development/verification.md) records release-preparation checks and the producer controls carried with these exact public artifacts. Those controls do not establish every full-pack recipe, physical input, equipment transfer, remote session, shader, or performance case. Preparing these distributions does not publish a release or update installed instances. Experimental world-runtime and Parachutist work are excluded.
