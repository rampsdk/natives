---
ns: CAMERA
naming: corroborated
---

## CREATE_CAMERA_WITH_PARAMS

```c
// 0xD81D29F467466460
int CREATE_CAMERA_WITH_PARAMS(Hash camHash, Vector3 pos, Vector3 rot, float fov, BOOL p8, int p9);
```

The game's scripts call it like this:

* `CREATE_CAMERA_WITH_PARAMS(DEFAULT_SCRIPTED_CAMERA, pos, rot, fov, 0, 2)`

## Parameters

* **camHash**: Values the game's scripts pass: `DEFAULT_SCRIPTED_CAMERA`
* **pos**:
* **rot**:
* **fov**: Values the game's scripts pass: `65f`, `45f`, `50f`, `49.5503f`, `40f`, `25f`
* **p8**:
* **p9**: Values the game's scripts pass: `2`, `0`
