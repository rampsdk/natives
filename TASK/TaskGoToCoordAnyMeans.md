---
ns: TASK
naming: verified
---

## TASK_GO_TO_COORD_ANY_MEANS

```c
// 0x8705C177A43BB734
void TASK_GO_TO_COORD_ANY_MEANS(Ped ped, Vector3 pos, float moveBlend, Vehicle vehicle, BOOL p4, int p5, float p6);
```

Sends the ped to a position. `moveBlend`: 1.0 walk, 2.0 run, 3.0 sprint. Giving it again restarts the ped's locomotion.

The game's scripts call it like this:

* `TASK_GO_TO_COORD_ANY_MEANS(ped, pos, 2f, entity, 0, 0x104083, -1f)`

## Parameters

* **ped**:
* **pos**:
* **moveBlend**:
* **vehicle**:
* **p4**:
* **p5**:
* **p6**: Not read; pass 0.
