---
ns: TASK
naming: corroborated
---

## TASK_FLEE_PED

```c
// 0x9202831602BAE8A5
void TASK_FLEE_PED(Ped ped, Ped fleeFromTarget, int p5, int64 p6);
```

The game's scripts call it like this:

* `TASK_FLEE_PED(ped, fleeFromTarget, 5, 0)`

## Parameters

* **ped**:
* **fleeFromTarget**:
* **p5**: Values the game's scripts pass: `5`, `8`, `4`, `1`, `0`, `17`
* **p6**: Values the game's scripts pass: `0`, `256`, `0x40000000`, `0x0000000100080180`, `0x1000000`, `0x10000000`
