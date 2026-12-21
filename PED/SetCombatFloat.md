---
ns: PED
naming: corroborated
---

## SET_COMBAT_FLOAT

```c
// 0xBE1267E300BE4B4E
void SET_COMBAT_FLOAT(Ped ped, int combatType, float newValue);
```

The game's scripts call it like this:

* `SET_COMBAT_FLOAT(ped, 52, 0.0)`

## Parameters

* **ped**:
* **combatType**: Values the game's scripts pass: `49 (PinnedDownHeavilySuppressedTime)`, `48 (PinnedDownHeavilySuppressedAmount)`, `51 (PinnedDownModeratelySuppressedTime)`, `50 (PinnedDownModeratelySuppressedAmount)`, `52 (PinnedDownTakeCoverAmount)`, `67 (WeaponPickupChance)`, `57 (TimeBetweenPeeks)`, `30 (MaxShootingDistance)`, `74 (MaxDrivebyShootingDistance)`, `44 (MinimumDistanceToTarget)`, `37`, `38`, `10`, `32 (MaxWeaponPickupDistance)`
* **newValue**: Values the game's scripts pass: `0.0`, `-1f`, `2f`, `0.7f`, `0.1f`, `5f`
