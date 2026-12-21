---
ns: TASK
naming: corroborated
---

## TASK_COMBAT_PED

```c
// 0xF8453B7B0E991B7B
void TASK_COMBAT_PED(Ped ped, Ped targetPed, Hash p2, int p3, int durationMs, int combatStyle);
```

The game's scripts call it like this:

* `TASK_COMBAT_PED(ped, targetPed, 0, 0, -1, 0)`

## Parameters

* **ped**:
* **targetPed**:
* **p2**: Values the game's scripts pass: `0`, `128`, `0x10080`, `0x10000`, `0x100000`, `8192`
* **p3**: Values the game's scripts pass: `0`, `16`, `0x1000000`, `0x100000`, `0x1000010`, `0x100010`
* **durationMs**: -1 for no limit.
* **combatStyle**: Values the game's scripts pass: 0 = default
