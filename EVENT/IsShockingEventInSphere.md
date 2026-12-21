---
ns: EVENT
naming: corroborated
---

## IS_SHOCKING_EVENT_IN_SPHERE

```c
// 0xF9F29CAB624B81E9
BOOL IS_SHOCKING_EVENT_IN_SPHERE(int eventType, Vector3 pos, float radius);
```

The game's scripts call it like this:

* `IS_SHOCKING_EVENT_IN_SPHERE(211, pos, 7f)`

## Parameters

* **eventType**: Values the game's scripts pass: `211`, `39`, `557`, `571`, `40`, `237`
* **pos**:
* **radius**: Values the game's scripts pass: `10f`, `20f`, `7f`, `25f`, `50f`, `2f`
