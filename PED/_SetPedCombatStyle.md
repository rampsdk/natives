---
ns: PED
naming: third-party
---

## _SET_PED_COMBAT_STYLE

```c
// 0x8BC575A37533FAF9
void _SET_PED_COMBAT_STYLE(Ped ped, Hash combatStyleHash, int p2, float duration);
```

The game's scripts call it like this:

* `_SET_PED_COMBAT_STYLE(ped, Script_AggressiveNoCover, 1, -1f)`

## Parameters

* **ped**:
* **combatStyleHash**: Values the game's scripts pass: `Script_AggressiveNoCover`, `Script_AggressiveMissionPed`, `Script_AttackClose`, `Script_LastManStanding_FightToTheDeath`, `Script_StandAndFire`, `Script_CautiousDefender`
* **p2**: Values the game's scripts pass: `1`, `2`
* **duration**: Values the game's scripts pass: `-1f`, `5f`, `10f`, `20f`, `15f`
