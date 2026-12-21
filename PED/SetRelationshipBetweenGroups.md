---
ns: PED
naming: corroborated
---

## SET_RELATIONSHIP_BETWEEN_GROUPS

```c
// 0xC8A5C85240DA1476
void SET_RELATIONSHIP_BETWEEN_GROUPS(int relationship, Hash group1, Hash group2);
```

The game's scripts call it like this:

* `SET_RELATIONSHIP_BETWEEN_GROUPS(5, Player, REL_GANG_FAP)`

## Parameters

* **relationship**: Values the game's scripts pass: `2`, `5`, `3`, `4`, `0`, `1`
* **group1**: Values the game's scripts pass: `Player`, `REL_PLAYER_ALLY`, `REL_PLAYER_ENEMY`, `0xA49E591C`, `REL_GANG_FAP`, `REL_PLAYER_COP`
* **group2**: Values the game's scripts pass: `Player`, `REL_PLAYER_ALLY`, `REL_PLAYER_ENEMY`, `0xA49E591C`, `REL_PLAYER_COP`, `REL_GANG_FAP`
