---
ns: PAD
naming: corroborated
---

## SET_INPUT_EXCLUSIVE

```c
// 0x11D6124E121B891A
void SET_INPUT_EXCLUSIVE(int control, Hash action);
```

The game's scripts call it like this:

* `SET_INPUT_EXCLUSIVE(0, INPUT_LOOK_UD)`

## Parameters

* **control**: Values the game's scripts pass: `0`
* **action**: Values the game's scripts pass: `INPUT_LOOK_UD`, `INPUT_LOOK_LR`, `0xE5840C9C`, `INPUT_PARACHUTE_PITCH_DOWN_ONLY`, `INPUT_MOVE_DOWN_ONLY`
