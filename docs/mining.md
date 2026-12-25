# Mining floating islands

For diamonds, platinum, and redstone, start under the broad middle of a main island. Follow a staircase into solid deepslate and dig a short test branch. If you break through to open sky, back up and try a higher level or move toward the center. The island narrows as you descend.

**You can start without knowing the island’s exact height.** For gold, try the lower half of the deepslate. For lapis, work near the change from deepslate to stone. Look for iron above that transition and copper closer to the surface. Use the Y coordinate at your feet when comparing tunnels.

## Pick a mining level

Use `/islands here` to identify the closest natural rock in your column. In survival, use exposed rock and test tunnels to find productive layers. Operators at level 2 or higher can run `/islands ores` for local targets and `/islands details` for the geological reference. A suggested level can fall in a cave or below a small island. These commands describe the planned rock and cannot see ore blocks.

Each main island has its own vertical scale. **B** marks its planned rock bottom and **S** marks its plateau. The actual surface can sit higher or lower. Smaller companions share their parent’s scale, so an ore band can fall below their floor. On tilted islands, the layers slope too. If you lose the band, try a short staircase before committing to another tunnel.

If you know both numbers, subtract B from S to get the span. Multiply the span by the fraction in the table, then add B. For example, with B = −34 and S = 246, the span is 280 blocks. One eighth of the way up is **Y1**. On another island, the same fraction can give a very different Y.

| What you want | Where to start, measured up from B | Example with B = −34 and S = 246 |
| --- | --- | --- |
| Diamond and platinum | ⅛ to ⅕ of the span | Y1–22 |
| Redstone | Start at ⅛. Try lower where the rock stays thick. | Y1–22, then Y−20 to −1 |
| A mix of deep ores with more room to dig | ¼ to ⅓ | Y36–59 |
| Gold | ⅜ to ½ | Y71–106, especially near Y81 |
| Lapis lazuli | Around ½ | Y106 |
| Iron | Around ⅝ | Y141 |
| Copper | Around ⅞ | Y211 |
| Zinc | Search along other mining routes. It has a broad range. | From near the bottom to just above Y246 |
| Coal | Upper slopes and high exposed rock | Start near Y246 and look uphill. |
| Emerald | High rock in mountain biomes | Try mountain slopes where the island rises above Y246. |

These are starting points for the current island ore rules. The table assumes level rock. A sloping island can have different targets at opposite ends of a tunnel. You can find ore outside the listed ranges, and some islands run out of rock before reaching the best height for mountain ores.

## Dig a strip mine

1. Cut a level main passage with a staircase back to the surface. Mark the return direction with torches on one side.
2. Dig one-block-wide, two-block-high branches off the passage. Leave two solid columns between parallel branches so each exposes a fresh wall.
3. Try several branches about 48 blocks long. Check the floor and ceiling as well as both walls. Check open walls and exposed ledges too. The island ore rules allow exposed ore, including on the underside.
4. If you keep crossing cavities, change direction or climb a few blocks. If you have plenty of solid rock but little redstone, try a lower level. Keep a floor under you and probe ahead before extending a drill.

## Follow a large iron or copper vein

For a steady supply of iron, keep your branches or drill near the ordinary underground peak, **Y141** on the example island. To hunt a large iron vein, go deeper. Large veins can branch through many layers and contain whole blocks of raw metal.

| Vein | What to look for | Vanilla reference range | Example with B = −34 and S = 246 |
| --- | --- | --: | --: |
| Iron | Deepslate iron ore mixed with tuff and blocks of raw iron | Y−60 to −8 | Y−25 to 90 |
| Copper | Copper ore mixed with granite and blocks of raw copper | Y0 to 50 | Y106–217 |

Tuff and granite also form on their own. If you find ore mixed through the rock, check above and below it before moving on. A block of raw metal is a strong clue. If the ore thins out, follow the surrounding rock a few blocks and check for another branch.

These ranges describe where large veins can form. An island may have very little rock near the bottom of the range, or no large vein at all. Both the original and current ore rules use the same ranges for large veins.

## Translate a vanilla mining guide

A [Minecraft 1.21 ore guide](https://progameguides.com/minecraft/minecraft-1-21-ore-distribution-best-level-for-all-ores-diamonds-gold-restone-and-more/) gives heights for a continuous Overworld. On an island, vanilla Y−64 maps to B and Y64 maps to S. The usual diamond target of Y−58 lands very close to the underside. Moving higher often gives you more room for long tunnels.

| Vanilla target | Example island with original rules | Same island with current rules |
| --- | --: | --: |
| Diamond and redstone, Y−58 | Y−21 | Y−20 |
| Ordinary gold, Y−16 | Y71 | Y81 |
| Lapis, Y0 | Y106 | Y106 |
| Underground iron, Y16 | Y141 | Y141 |
| Copper, Y48 | Y211 | Y211 |

To translate another underground target, add 64 to the vanilla Y, multiply by the span, divide by 128, and round down. Add B. Above vanilla Y64, add the height above 64 directly to S.

The current rules stretch the diamond, platinum, redstone, and ordinary gold ranges upward while keeping the same bottom. They also give ordinary diamond, platinum, and redstone more chances to form.

For these four ores, add a small lift to the translated level. Divide the span by 20, round down, and cap the result at 16 blocks. At vanilla Y0 and above, use the full lift. Between Y−64 and Y0, multiply the lift by (vanilla Y + 64) / 64 and round down before adding it. Extra gold in badlands uses the original scale.

The table shows where a vein can start. It can spread through neighboring levels.

Start a fresh world for this Skyweave build. Keep the original pack and a backup for older worlds. The generator saves its ore settings with the world and checks them when you reopen it.
