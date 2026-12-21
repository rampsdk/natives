---
ns: TASK
naming: corroborated
---

## TASK_USE_SCENARIO_POINT

```c
// 0xB4957DE3332519CD
void TASK_USE_SCENARIO_POINT(Ped p0, Entity p1, int p2, int p3, BOOL p4, BOOL p5, Hash p6, BOOL p7, float p8, BOOL p9, BOOL p10);
```

The game's scripts call it like this:

* `TASK_USE_SCENARIO_POINT(ped, scenario, conditionalAnim, p3, 0, 0, 1, 0, 0, -1f, 0, 0)`

## Parameters

* **p0**:
* **p1**:
* **p2**:
* **p3**: Values the game's scripts pass: `0`, `-1`, `10000`, `30000`, `15000`, `20000`
* **p4**:
* **p5**:
* **p6**: Values the game's scripts pass: `0`, `0xAED6A34C`, `0x3E5C6B0D`
* **p7**:
* **p8**: Values the game's scripts pass: `-1f`, `0.0`, `1.5f`, `0.5f`, `0.1f`, `1f`
* **p9**:
* **p10**:
