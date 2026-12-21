---
ns: TASK
naming: third-party
---

## _TASK_GUARD_DEFENSIVE_AREA

```c
// 0x89453293E0364CC6
void _TASK_GUARD_DEFENSIVE_AREA(Ped ped, int volume, Entity pos, float heading, float patrolProximity, int duration);
```

The game's scripts call it like this:

* `_TASK_GUARD_DEFENSIVE_AREA(ped, volume, pos, heading, 10f, -1)`

## Parameters

* **ped**:
* **volume**:
* **pos**:
* **heading**:
* **patrolProximity**: Values the game's scripts pass: `10f`, `0.0`, `15f`
* **duration**: Values the game's scripts pass: `-1`
