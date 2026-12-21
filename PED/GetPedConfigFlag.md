---
ns: PED
naming: corroborated
---

## GET_PED_CONFIG_FLAG

```c
// 0x376D4AEC811ACEE7
BOOL GET_PED_CONFIG_FLAG(Ped ped, int flagId);
```

## Parameters

* **ped**:
* **flagId**: Values the game's scripts pass: `540`, `490`, `528 (PCF_DisableClimbing)`, `135 (PCF_DisableEvasiveStep)`, `36 (PCF_DisableLadderClimbing)`, `106 (PCF_OneShotWillKillPed)`, `206 (PCF_IsScuba)`, `1034`, `197 (PCF_BlockWeaponSwitching)`, `972`, `539`, `293`, `807`, `526`
