---
ns: EVENT
naming: third-party
---

## ADD_SHOCKING_EVENT_AT_POSITION

```c
// 0xF64ADA162607BAAB
int ADD_SHOCKING_EVENT_AT_POSITION(int eventType, Vector3 p1, float x, float y, float z, float p4, float p5, float p6, float p7, Vector3 p9, float p8, int p9, int p10);
```

The game's scripts call it like this:

* `ADD_SHOCKING_EVENT_AT_POSITION(461, p1, -1f, 3.40282e+38f, 3.40282e+38f, 2f, 2f, -1f, -1f, p9, -1f, 4, -1)`

## Parameters

* **eventType**: Values the game's scripts pass: `137`, `128`, `160`, `161`, `133`, `131`
* **p1**:
* **x**: Values the game's scripts pass: `-1f`, `0.0`, `2000f`, `30f`, `10f`, `8f`
* **y**: Values the game's scripts pass: `-1f`, `400f`, `50f`, `150f`, `3.40282e+38f`, `65f`
* **z**: Values the game's scripts pass: `-1f`, `50f`, `10f`, `400f`, `150f`, `3.40282e+38f`
* **p4**: Values the game's scripts pass: `-1f`, `2f`
* **p5**: Values the game's scripts pass: `-1f`, `2f`
* **p6**: Values the game's scripts pass: `-1f`
* **p7**: Values the game's scripts pass: `-1f`
* **p9**: Values the game's scripts pass: `-1`, `4`, `0`
* **p8**: Values the game's scripts pass: `-1f`
* **p9**: Values the game's scripts pass: `-1`, `4`, `0`
* **p10**: Values the game's scripts pass: `-1`
