---
ns: PED
naming: corroborated
---

## SET_PED_COMBAT_ATTRIBUTES

```c
// 0xF86A1FE660886B8C
void SET_PED_COMBAT_ATTRIBUTES(Ped ped, int attributeIndex, BOOL enabled);
```

The game's scripts call it like this:

* `SET_PED_COMBAT_ATTRIBUTES(ped, 28, 1)`

## Parameters

* **ped**:
* **attributeIndex**: Values the game's scripts pass: `28 (CanShootWithoutLos)`, `8`, `102 (UseCover)`, `7 (AlwaysFight)`, `75 (LeaveVehicles)`, `6 (AlwaysEquipBestWeapon)`, `43 (DisableFleeFromCombat)`, `115 (UseVehicle)`, `24 (CanIgnoreBlockedLosWeighting)`, `16 (CanCharge)`, `61 (DoDrivebys)`, `13 (CanArrest)`, `85`, `36 (DisableAllRandomsFlee)`
* **enabled**:
