---
ns: TASK
naming: corroborated
---

## CREATE_SCENARIO_POINT_HASH

```c
// 0xBE24A75E6B48BA31
Entity CREATE_SCENARIO_POINT_HASH(Entity p0, Hash p1, Vector3 p2, float p3, Any p4, float p5, BOOL p6);
```

The game's scripts call it like this:

* `CREATE_SCENARIO_POINT_HASH(p0, scenarioHash, pos, heading, 0, 0.0, 1)`

## Parameters

* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**: Not read; pass 0.
* **p6**: Values the game's scripts pass: `0.0`, `-1f`
