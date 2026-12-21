---
ns: TASK
naming: corroborated
---

## TASK_FOLLOW_TO_OFFSET_OF_ENTITY

```c
// 0xCA847381CFB51BD1
void TASK_FOLLOW_TO_OFFSET_OF_ENTITY(Ped ped, Entity entity, Vector3 offset, float movementSpeed, int timeout, float stoppingRange, BOOL p9, BOOL walkOnly, BOOL p11, BOOL p12, BOOL p13);
```

The game's scripts call it like this:

* `TASK_FOLLOW_TO_OFFSET_OF_ENTITY(ped, entity, offset, 3f, -1, 2f, 0, 1, 0, 0, 0)`

## Parameters

* **ped**:
* **entity**:
* **offset**:
* **movementSpeed**: Values the game's scripts pass: `3f`
* **timeout**: Values the game's scripts pass: `-1`
* **stoppingRange**: Values the game's scripts pass: `2f`
* **p9**: Not read; pass 0.
* **walkOnly**: Not read; pass 0.
* **p11**:
* **p12**: Not read; pass 0.
* **p13**:
