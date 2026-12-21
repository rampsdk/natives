---
ns: PED
naming: corroborated
---

## SET_PED_CONFIG_FLAG

```c
// 0x40BE3B9CE6EC01B3
void SET_PED_CONFIG_FLAG(Ped ped, int flagId, BOOL value);
```

The game's scripts call it like this:

* `SET_PED_CONFIG_FLAG(ped, 98, 1)`

## Parameters

* **ped**:
* **flagId**: Values the game's scripts pass: `98 (PCF_DisableTalkTo)`, `255`, `241 (PCF_DisableInteractionLockonOnTargetPed)`, `146`, `526`, `135 (PCF_DisableEvasiveStep)`, `539`, `528 (PCF_DisableClimbing)`, `859`, `771`, `25 (PCF_DisableMelee)`, `375 (PCF_AllowMissionPedToFlee)`, `7 (PCF_DontInfluenceWantedLevel)`, `237 (PCF_ForceInteractionLockonOnTargetPed)`
* **value**:
