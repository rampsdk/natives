---
ns: PAD
naming: corroborated
---

## IS_CONTROL_RELEASED

```c
// 0x0C7788229B711C18
BOOL IS_CONTROL_RELEASED(int control, Hash action);
```

The game's scripts call it like this:

* `IS_CONTROL_RELEASED(0, INPUT_VEH_CAR_ACCELERATE)`

## Parameters

* **control**: Values the game's scripts pass: `0`
* **action**: Values the game's scripts pass: `INPUT_VEH_CAR_ACCELERATE`, `INPUT_INSPECT_ZOOM`
