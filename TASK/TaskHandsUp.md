---
ns: TASK
naming: corroborated
---

## TASK_HANDS_UP

```c
// 0x865806EF0D154CE6
void TASK_HANDS_UP(Ped ped, int duration, Ped facingPed, int timeToFacePed, int flags);
```

The game's scripts call it like this:

* `TASK_HANDS_UP(ped, -1, facingPed, -1, 0)`

## Parameters

* **ped**:
* **duration**: Values the game's scripts pass: `-1`, `500`, `100`, `5000`, `2000`, `1000`
* **facingPed**:
* **timeToFacePed**: Values the game's scripts pass: `-1`
* **flags**: Values the game's scripts pass: `0`, `1`
