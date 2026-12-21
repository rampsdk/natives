---
ns: TASK
naming: corroborated
---

## TASK_GO_TO_COORD_WHILE_AIMING_AT_COORD

```c
// 0xC7A4753FEECEA54C
void TASK_GO_TO_COORD_WHILE_AIMING_AT_COORD(Ped ped, Vector3 p4, Vector3 p5, float p6, float p7, int p8, int p9, Hash p10, Entity p15);
```

The game's scripts call it like this:

* `TASK_GO_TO_COORD_WHILE_AIMING_AT_COORD(ped, p4, p5, 2f, 2f, 0, 0, FIRING_PATTERN_BURST_FIRE, p15)`

## Parameters

* **ped**:
* **p4**:
* **p5**:
* **p6**: Values the game's scripts pass: `1f`, `2f`, `1.5f`, `3f`, `0.5f`, `0.8f`
* **p7**: Values the game's scripts pass: `0.5f`, `2f`, `0.1f`, `0.0`, `0.2f`, `0.001f`
* **p8**: Values the game's scripts pass: `0`, `2`, `32768`, `1`, `32`, `1026`
* **p9**: Values the game's scripts pass: `0`, `68`, `64`, `4`, `196`, `132`
* **p10**: Values the game's scripts pass: `FIRING_PATTERN_BURST_FIRE`, `FIRING_PATTERN_FULL_AUTO`, `0`
* **p15**:
