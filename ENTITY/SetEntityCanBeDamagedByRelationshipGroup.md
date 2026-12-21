---
ns: ENTITY
naming: corroborated
---

## SET_ENTITY_CAN_BE_DAMAGED_BY_RELATIONSHIP_GROUP

```c
// 0x79B61FEAF10E504E
void SET_ENTITY_CAN_BE_DAMAGED_BY_RELATIONSHIP_GROUP(Entity entity, BOOL bCanBeDamaged, Hash relGroup);
```

The game's scripts call it like this:

* `SET_ENTITY_CAN_BE_DAMAGED_BY_RELATIONSHIP_GROUP(entity, 0, REL_PLAYER_ALLY)`

## Parameters

* **entity**:
* **bCanBeDamaged**:
* **relGroup**: Values the game's scripts pass: `REL_PLAYER_ALLY`, `REL_PLAYER_ENEMY`, `REL_GANG_CASHCITY`, `REL_GANG`, `0xA49E591C`, `Criminal`
