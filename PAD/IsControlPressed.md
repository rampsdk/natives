---
ns: PAD
naming: verified
---

## IS_CONTROL_PRESSED

```c
// 0x6A8DA5B50C5DE432
BOOL IS_CONTROL_PRESSED(int control, Hash action);
```

The game's scripts call it like this:

* `IS_CONTROL_PRESSED(0, INPUT_VEH_ACCELERATE)`

## Parameters

* **control**: Values the game's scripts pass: `0`, `2`, `1`
* **action**: Values the game's scripts pass: `INPUT_VEH_ACCELERATE`, `INPUT_AIM`, `INPUT_VEH_BRAKE`, `INPUT_VEH_CAR_ACCELERATE`, `INPUT_VEH_CAR_BRAKE`, `INPUT_ATTACK`
