---
ns: ENTITY
naming: corroborated
---

## SET_ENTITY_ONLY_DAMAGED_BY_RELATIONSHIP_GROUP

```c
// 0x0F522EFB93E0955D
void SET_ENTITY_ONLY_DAMAGED_BY_RELATIONSHIP_GROUP(Entity entity, BOOL p1, Hash relationshipGroup);
```

The game's scripts call it like this:

* `SET_ENTITY_ONLY_DAMAGED_BY_RELATIONSHIP_GROUP(entity, 1, Player)`

## Parameters

* **entity**:
* **p1**:
* **relationshipGroup**: Values the game's scripts pass: `Player`, `REL_PLAYER_ALLY`
