---
ns: CAMERA
naming: corroborated
---

## SET_CAM_ACTIVE_WITH_INTERP

```c
// 0x783E537074EA51D6
void SET_CAM_ACTIVE_WITH_INTERP(int camTo, int camFrom, int duration, int easeLocation, int easeRotation);
```

The game's scripts call it like this:

* `SET_CAM_ACTIVE_WITH_INTERP(camTo, camFrom, duration, 21, 21)`

## Parameters

* **camTo**:
* **camFrom**:
* **duration**: Values the game's scripts pass: `500`, `2000`, `750`, `3000`, `0`, `5000`
* **easeLocation**: Values the game's scripts pass: `21`, `9`, `0`, `5`, `4`, `18`
* **easeRotation**: Values the game's scripts pass: `21`, `9`, `0`, `18`
