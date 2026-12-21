---
ns: TASK
naming: corroborated
---

## TASK_COMBAT_HATED_TARGETS

```c
// 0x5D642A687E7D4A9E
void TASK_COMBAT_HATED_TARGETS(Ped ped, Vector3 ped, float radius, int durationMs, int p4, int p5, int combatStyle, float p7);
```

The game's scripts call it like this:

* `TASK_COMBAT_HATED_TARGETS(ped, ped, 100f, -1, 0, 0, 0, -1f)`

## Parameters

* **ped**:
* **ped**:
* **radius**: Values the game's scripts pass: `100f`, `250f`, `50f`, `200f`, `15f`, `1000f`
* **durationMs**: -1 for no limit.
* **p4**: Values the game's scripts pass: `0`, `128`, `0x100000`, `0x100080`, `0x20080`, `0x10000`
* **p5**: Values the game's scripts pass: `0`, `6`, `2`, `4`, `134`, `32`
* **combatStyle**: Values the game's scripts pass: voir TASK_COMBAT_PED
* **p7**: Values the game's scripts pass: `-1f`, `5f`, `20f`, `0.0`, `3f`
