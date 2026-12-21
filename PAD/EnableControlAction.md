---
ns: PAD
naming: verified
---

## ENABLE_CONTROL_ACTION

```c
// 0xA29B3EAACAEDDFDA
void ENABLE_CONTROL_ACTION(int control, Hash action, BOOL enableRelatedActions);
```

The game's scripts call it like this:

* `ENABLE_CONTROL_ACTION(0, INPUT_ENTER, 1)`

## Parameters

* **control**: Values the game's scripts pass: `0`
* **action**: Values the game's scripts pass: `INPUT_ENTER`, `INPUT_VEH_ACCELERATE`, `INPUT_VEH_CAR_ACCELERATE`, `INPUT_DANCE`
* **enableRelatedActions**: Not read; pass 0.
