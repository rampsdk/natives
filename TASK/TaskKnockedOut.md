---
ns: TASK
naming: corroborated
---

## TASK_KNOCKED_OUT

```c
// 0xF5B6A5D706FBD80F
void TASK_KNOCKED_OUT(Ped ped, int p1, BOOL permanently);
```

The game's scripts call it like this:

* `TASK_KNOCKED_OUT(ped, 0, 1)`

## Parameters

* **ped**:
* **p1**: Values the game's scripts pass: `0`, `-1`, `1000`, `10000`, `25000`, `60000`
* **permanently**:
