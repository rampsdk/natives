---
ns: TASK
naming: corroborated
---

## TASK_WANDER_IN_AREA

```c
// 0x5C5F0CEA1FABCB93
void TASK_WANDER_IN_AREA(Ped ped, Vector3 pos, float radius, float p5, float p6, BOOL p7);
```

The game's scripts call it like this:

* `TASK_WANDER_IN_AREA(ped, pos, 4f, 3f, 6f, 0)`

## Parameters

* **ped**:
* **pos**:
* **radius**: Values the game's scripts pass: `25f`, `4f`, `100f`, `15f`, `30f`, `2f`
* **p5**: Values the game's scripts pass: `3f`, `0.0`, `1f`
* **p6**: Values the game's scripts pass: `6f`, `0.0`, `2f`, `15f`
* **p7**:
