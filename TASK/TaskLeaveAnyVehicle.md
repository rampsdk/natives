---
ns: TASK
naming: corroborated
---

## TASK_LEAVE_ANY_VEHICLE

```c
// 0xC090DDB8AFB2AB20
void TASK_LEAVE_ANY_VEHICLE(Ped ped, int p1, int taskFlag);
```

The game's scripts call it like this:

* `TASK_LEAVE_ANY_VEHICLE(ped, 0, 0)`

## Parameters

* **ped**:
* **p1**: Values the game's scripts pass: `0`, `1000`, `2000`, `3000`, `500`, `5`
* **taskFlag**: Values the game's scripts pass: `0`, `1`, `64`, `0x1000000`, `512`, `8`
