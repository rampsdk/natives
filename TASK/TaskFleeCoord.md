---
ns: TASK
naming: corroborated
---

## TASK_FLEE_COORD

```c
// 0x40B49B1BA7BD7DB7
void TASK_FLEE_COORD(Ped ped, Vector3 pos, int duration, int64 p8);
```

The game's scripts call it like this:

* `TASK_FLEE_COORD(ped, pos, 5, 0)`

## Parameters

* **ped**:
* **pos**:
* **duration**: Values the game's scripts pass: `8`, `5`, `18`, `7`, `11`, `20`
* **p8**: Values the game's scripts pass: `0`, `256`, `0x10000`, `0x0000000100200000`, `0x100000000`, `0x0000000000004080`
