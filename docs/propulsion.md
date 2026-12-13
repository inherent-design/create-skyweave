# Use Propulsion machinery

The pack selects Propulsion 2.1. The [0.26.0 update](releases/0.26.0.md) introduced the 2.0 migration. Review these migration boundaries before using an older aircraft. Production and aircraft balance remain largely unplaytested; native mod behavior is the starting point.

## Moving an older aircraft to the 2.x family

- Wing and Tempered Wing can no longer be crafted. Use the native stonecutter recipe: one zinc ingot produces four Copycat Wings.
- Placed Tilt Adapters and Advanced Tilt Adapters remain in saves but no longer function. Rebuild affected controls with supported 2.0 components; the pack does not automatically replace blocks or refund parts.
- ComputerCraft thruster APIs use pN. Scripts using the removed kN methods need updating before operating machinery.
- The configuration layout changed. Fresh source defaults follow 2.0; old 1.x tuning is not a qualified balance profile for this version. Existing edited-file conflicts still need normal reconciliation when installing an update.

## Native operation

RCS Thrusters work without fuel or energy. Optional hydrazine increases their thrust; the native default multiplier is two. Solid Fuel Thrusters continue burning once lit and can draw the next fuel item through an open hatch. Account for that behavior when designing shutdown and fuel handling.

Native 2.x machinery recipes, thrust, heating, and fuel settings remain the trial baseline except for documented corrections. Platinum keeps Create's shared metal-processing yields and XP rather than Propulsion's competing crushing variants. The pack does not add replacement resource routes merely because disabled-Nether access leaves a production chain incomplete. Use the loaded recipe viewer to check current ingredients; a crafting route alone does not establish a working aircraft or a safe return journey.

The [progression review](developers/progression.md#propulsion-20-alpha-trial) records the selected recipe/configuration policy and qualification limits. [Upstream 2.0 changes](https://modrinth.com/mod/create-propulsion-simulated/version/im6InMNC) describe the wider machinery and API changes.
