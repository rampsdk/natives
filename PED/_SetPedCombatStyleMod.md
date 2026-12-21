---
ns: PED
naming: third-party
---

## _SET_PED_COMBAT_STYLE_MOD

```c
// 0x5917EB1574E171CA
void _SET_PED_COMBAT_STYLE_MOD(Ped ped, Hash combatStyleModHash, float duration);
```

The game's scripts call it like this:

* `_SET_PED_COMBAT_STYLE_MOD(ped, Script_BlockSuppressionMod, -1f)`

## Parameters

* **ped**:
* **combatStyleModHash**: Values the game's scripts pass: `Script_ForceCoverStepout`, `Script_BlockSuppressionMod`, `Script_UseCombatLoco`, `Script_AllowCharge`, `Script_AlwaysUseDefensiveAreaDirectionForCover`, `Script_DrivebyAuto`
* **duration**: Values the game's scripts pass: `-1f`, `20f`, `10f`, `30f`, `3f`, `5f`
