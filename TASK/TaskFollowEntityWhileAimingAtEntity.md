---
ns: TASK
naming: third-party
---

## TASK_FOLLOW_ENTITY_WHILE_AIMING_AT_ENTITY

```c
// 0xEBD307C0D2ACD155
void TASK_FOLLOW_ENTITY_WHILE_AIMING_AT_ENTITY(Ped p0, Entity p1, Entity p2, BOOL p3, int p4, float p5, float p6, int p7);
```

The game's scripts call it like this:

* `TASK_FOLLOW_ENTITY_WHILE_AIMING_AT_ENTITY(ped, p1, p2, p3, 0, 20000, 0.5f, 2f, 0)`

## Parameters

* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**: Values the game's scripts pass: `20000`, `-1`
* **p6**: Values the game's scripts pass: `3f`, `10f`, `0.5f`, `5f`
* **p7**: Values the game's scripts pass: `1.5f`, `2f`
