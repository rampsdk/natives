---
ns: PAD
naming: corroborated
---

## IS_CONTROL_JUST_RELEASED

```c
// 0x62C7BE19AF06BFDA
BOOL IS_CONTROL_JUST_RELEASED(int control, Hash action);
```

The game's scripts call it like this:

* `IS_CONTROL_JUST_RELEASED(0, INPUT_GAME_MENU_CANCEL)`

## Parameters

* **control**: Values the game's scripts pass: `0`, `2`
* **action**: Values the game's scripts pass: `INPUT_GAME_MENU_CANCEL`, `INPUT_MINIGAME_QUIT`, `INPUT_GAME_MENU_ACCEPT`, `INPUT_CONTEXT_A`, `INPUT_CONTEXT_B`, `INPUT_MINIGAME_ARCADE_PAUSE`
