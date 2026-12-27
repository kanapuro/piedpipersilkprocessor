# Silk Processor for off-the-grid lots

My edit of PiedPiper's Silk Processor for The Sims 4. The processor turns raw silk from the Silk Farm into processed silk. You can then dye it in seven colors.

## History

| Milestone | Date |
| --- | --- |
| Earliest surviving copy of my edit | February 13, 2024 |
| Last recorded package update | February 13, 2024 |
| Support discontinued | July 29, 2024 |
| Source archive rebuilt | December 27, 2026 |

The package dates to [The Sims 4 patch 1.104](https://forums.ea.com/discussions/the-sims-4-mods-and-custom-content-en/mod-and-cc-issues-discussion-and-support-1-104-jan-16-2024-game-update/9357548/replies/9357576). The exact build I played on is unknown. I stopped maintaining this edit in July. I have no later compatibility check on record.

## Build and install

Run `python build.py` with Python 3.10 or newer. The script creates `build/kanapuro_PiedPiper_SilkProcessor_OTG.package` using only the standard library.

The original [PiedPiper](https://www.patreon.com/PiedPiperSimland) dependencies are still required and are separate downloads. Use one copy of the processor in your Mods folder. To check the edit, try steaming and dyeing silk on an off-the-grid lot in a separate save.

## Editing the processor

- Start with `resources/tuning/object/object_SilkProcessor.xml` for the object and its interactions.
- The `interaction` and `recipe` folders under `resources/tuning` contain the crafting steps and recipes.
- The package uses the same 37 strings in all 18 language tables. Edit `resources/strings.json` to change them together.
- `resources/textures` contains the DDS files. Other object resources remain in their original binary formats under `resources/binary`, grouped by type ID.

The rebuilt package matched all 177 original resources after decompression. The resource IDs in `index.json` keep references between objects, recipes and interactions intact.
