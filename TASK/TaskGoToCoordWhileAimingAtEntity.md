---
ns: TASK
naming: third-party
---

## TASK_GO_TO_COORD_WHILE_AIMING_AT_ENTITY

```c
// 0x152651B84D5E9BBB
void TASK_GO_TO_COORD_WHILE_AIMING_AT_ENTITY(Ped ped1, Vector3 pos, Ped ped2, float p7, float p8, int p11, int firingPattern, Hash p13, Entity p14);
```

The game's scripts call it like this:

* `TASK_GO_TO_COORD_WHILE_AIMING_AT_ENTITY(ped1, pos, ped2, 2f, 0.5f, 9, 576, FIRING_PATTERN_BURST_FIRE, p14)`

## Parameters

* **ped1**:
* **pos**:
* **ped2**:
* **p7**: Values the game's scripts pass: `2f`, `1f`, `1.5f`, `2f`, `3f`, `1.8f`
* **p8**: Values the game's scripts pass: `0.5f`, `1.5f`, `0.1f`, `3f`, `7f`, `4f`
* **p11**: Values the game's scripts pass: `0`, `41`, `9`, `2`, `8`, `1033`
* **firingPattern**: Values the game's scripts pass: `68`, `64`, `0`, `196`, `192`, `576`
* **p13**: Values the game's scripts pass: `FIRING_PATTERN_BURST_FIRE`, `FIRING_PATTERN_FULL_AUTO`, `0`, `FIRING_PATTERN_SLOW_SHOT`
* **p14**:
