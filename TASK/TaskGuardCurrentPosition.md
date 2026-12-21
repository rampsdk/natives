---
ns: TASK
naming: corroborated
---

## TASK_GUARD_CURRENT_POSITION

```c
// 0x8D1C034BB5A75B85
void TASK_GUARD_CURRENT_POSITION(Ped ped, float p1, float p2, BOOL p3);
```

The game's scripts call it like this:

* `TASK_GUARD_CURRENT_POSITION(ped, 10f, 10f, 0)`

## Parameters

* **ped**:
* **p1**: Values the game's scripts pass: `10f`, `0.0`, `3f`, `2f`
* **p2**: Values the game's scripts pass: `10f`, `3f`, `0.0`, `2f`, `1.5f`
* **p3**:
