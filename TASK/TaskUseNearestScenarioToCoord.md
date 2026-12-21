---
ns: TASK
naming: corroborated
---

## TASK_USE_NEAREST_SCENARIO_TO_COORD

```c
// 0x9991D4F1CDD40215
void TASK_USE_NEAREST_SCENARIO_TO_COORD(Ped ped, Vector3 pos, float distance, int duration, BOOL p6, BOOL p7, BOOL p8, BOOL p9);
```

The game's scripts call it like this:

* `TASK_USE_NEAREST_SCENARIO_TO_COORD(ped, pos, 1f, 0, 0, 0, 0, 0)`

## Parameters

* **ped**:
* **pos**:
* **distance**: Values the game's scripts pass: `1f`, `5f`, `20f`, `0.0`, `2f`, `10f`
* **duration**: Values the game's scripts pass: `0`, `-1`, `5000`
* **p6**:
* **p7**:
* **p8**:
* **p9**:
