---
ns: TASK
naming: third-party
---

## TASK_GO_TO_ENTITY_WHILE_AIMING_AT_ENTITY

```c
// 0x2CADEF1668B9A779
void TASK_GO_TO_ENTITY_WHILE_AIMING_AT_ENTITY(Ped p0, Entity p1, Entity p2, float p3, float p4, int p5, int p6, Hash p7);
```

The game's scripts call it like this:

* `TASK_GO_TO_ENTITY_WHILE_AIMING_AT_ENTITY(ped, p3, p4, p5, 1f, 3f, 32, 64, FIRING_PATTERN_BURST_FIRE)`

## Parameters

* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**: Values the game's scripts pass: `1f`, `1.5f`, `2f`, `0.5f`, `3f`, `3.8f`
* **p7**: Values the game's scripts pass: `0.5f`, `3f`, `5f`, `2f`, `4f`, `1.75f`
