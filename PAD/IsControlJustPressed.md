---
ns: PAD
naming: verified
---

## IS_CONTROL_JUST_PRESSED

```c
// 0xE224B6D0A7FBE8EF
BOOL IS_CONTROL_JUST_PRESSED(int control, Hash action);
```

The game's scripts call it like this:

* `IS_CONTROL_JUST_PRESSED(0, INPUT_VEH_EXIT)`

## Parameters

* **control**: Values the game's scripts pass: `0`, `2`, `1`
* **action**: Values the game's scripts pass: `INPUT_VEH_EXIT`, `INPUT_VEH_ACCELERATE`, `INPUT_GAME_MENU_DOWN`, `INPUT_GAME_MENU_UP`, `INPUT_VEH_BRAKE`, `INPUT_VEH_HANDBRAKE`
