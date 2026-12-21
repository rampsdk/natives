---
ns: TASK
naming: corroborated
---

## TASK_GO_TO_ENTITY

```c
// 0x14F2E77D95F8EDBA
void TASK_GO_TO_ENTITY(Ped ped, Entity target, int duration, float speed, float p5);
```

The game's scripts call it like this:

* `TASK_GO_TO_ENTITY(ped, target, 20000, 3f, 2f)`

## Parameters

* **ped**:
* **target**:
* **duration**: Values the game's scripts pass: `-1`, `20000`, `2`, `40000`, `0x13880`, `4000`
* **speed**: Values the game's scripts pass: `0.5f`, `3f`, `5f`, `1.5f`, `2f`, `4f`
* **p5**: Values the game's scripts pass: `2f`, `1.5f`, `3f`, `1.3f`, `1.25f`, `4f`
