---
ns: PLAYER
naming: third-party
---

## _MODIFY_PLAYER_UI_PROMPT_FOR_PED

```c
// 0x0658B9CA5C24C812
void _MODIFY_PLAYER_UI_PROMPT_FOR_PED(int player, Ped ped, Hash promptType, int promptMode, BOOL enabled);
```

The game's scripts call it like this:

* `_MODIFY_PLAYER_UI_PROMPT_FOR_PED(player, ped, 0x8DFB354, 1, 1)`

## Parameters

* **player**:
* **ped**:
* **promptType**: Values the game's scripts pass: `0x8DFB354`, `0x63364687`, `0x113C7ECD`, `0xEDBABEB`, `0x36ACAD35`, `0x58E3314A`
* **promptMode**: Values the game's scripts pass: `0`, `1`
* **enabled**:
