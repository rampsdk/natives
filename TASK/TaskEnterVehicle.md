---
ns: TASK
naming: corroborated
---

## TASK_ENTER_VEHICLE

```c
// 0xB92F63573DF1AF55
void TASK_ENTER_VEHICLE(Ped ped, Vehicle vehicle, int timeout, int seat, float speed, int flag);
```

The game's scripts call it like this:

* `TASK_ENTER_VEHICLE(ped, vehicle, 20000, -1, 2f, 1)`

## Parameters

* **ped**:
* **vehicle**:
* **timeout**: Values the game's scripts pass: `-1`, `20000`, `40000`, `10000`, `5000`, `60000`
* **seat**: Values the game's scripts pass: `-1`, `0`, `0xFFFFFFFE`, `2`, `1`, `8`
* **speed**: Values the game's scripts pass: `2f`, `1f`, `1.5f`, `3f`, `2f`, `0.5f`
* **flag**: Values the game's scripts pass: `1`, `1025`, `513`, `1024`, `4097`, `4096`
