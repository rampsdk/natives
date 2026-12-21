---
ns: CAMERA
naming: corroborated
---

## RENDER_SCRIPT_CAMS

```c
// 0x1B6BD1B0CCD7EE98
void RENDER_SCRIPT_CAMS(BOOL render, BOOL ease, int easeTime, BOOL p3, BOOL p4, int renderingFlags);
```

The game's scripts call it like this:

* `RENDER_SCRIPT_CAMS(0, 0, 3000, 1, 0, 0)`

## Parameters

* **render**:
* **ease**:
* **easeTime**: Values the game's scripts pass: `3000`, `2000`, `0`, `500`, `1500`, `10000`
* **p3**:
* **p4**:
* **renderingFlags**: Values the game's scripts pass: `0`
