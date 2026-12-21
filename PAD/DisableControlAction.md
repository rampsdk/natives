---
ns: PAD
naming: verified
---

## DISABLE_CONTROL_ACTION

```c
// 0xF863094301664992
void DISABLE_CONTROL_ACTION(int control, Hash action, BOOL disableRelatedActions);
```

The game's scripts call it like this:

* `DISABLE_CONTROL_ACTION(0, INPUT_ENTER, 1)`

## Parameters

* **control**: Values the game's scripts pass: `0`, `1`
* **action**: Values the game's scripts pass: `INPUT_ENTER`, `INPUT_LOOK_BEHIND`, `0x3A87B2D8`, `INPUT_PARACHUTE_DEPLOY`, `INPUT_VEH_EXIT`, `0xA9F2F468`
* **disableRelatedActions**:
