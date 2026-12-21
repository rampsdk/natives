---
ns: TASK
naming: corroborated
---

## TASK_GO_TO_COORD_ANY_MEANS_EXTRA_PARAMS

```c
// 0x3024E436E22BA061
void TASK_GO_TO_COORD_ANY_MEANS_EXTRA_PARAMS(Ped ped, Vector3 pos, float speed, Vehicle p5, BOOL p6, Hash walkingStyle, float p8, float p9, float p10, int p11, float p12);
```

The game's scripts call it like this:

* `TASK_GO_TO_COORD_ANY_MEANS_EXTRA_PARAMS(ped, pos, 2f, p5, 0, 0x104083, -1f, 0.0, 20f, 16, 100f)`

## Parameters

* **ped**:
* **pos**:
* **speed**: Values the game's scripts pass: `1.3f`, `2f`, `0.65f`, `3f`
* **p5**:
* **p6**: Not read; pass 0.
* **walkingStyle**: Values the game's scripts pass: `0x104083`
* **p8**: Values the game's scripts pass: `-1f`
* **p9**: Values the game's scripts pass: `0.0`
* **p10**: Values the game's scripts pass: `20f`
* **p11**: Values the game's scripts pass: `16`, `0`
* **p12**: Values the game's scripts pass: `100f`, `9999f`, `200f`
