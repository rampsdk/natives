---
ns: CAMERA
naming: corroborated
---

## SET_CAM_ROT

```c
// 0xF52878E69C20597E
void SET_CAM_ROT(int cam, Vector3 rot, int rotationOrder, BOOL p3);
```

The game's scripts call it like this:

* `SET_CAM_ROT(cam, rot, 2, 1)`

## Parameters

* **cam**:
* **rot**:
* **rotationOrder**: Values the game's scripts pass: `2`, `0`
* **p3**:
