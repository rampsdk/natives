---
ns: ENTITY
naming: verified
---

## SET_ENTITY_HEALTH

```c
// 0x742054EA53D89812
void SET_ENTITY_HEALTH(Entity entity, int health, Entity source, BOOL p3, BOOL p4);
```

Sets the entity's health. A ped dies at 0.

The game's scripts call it like this:

* `SET_ENTITY_HEALTH(entity, 0, entityKilledBy, 1, 1)`

## Parameters

* **entity**:
* **health**:
* **source**:
* **p3**:
* **p4**:
