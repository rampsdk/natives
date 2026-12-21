---
ns: PED
naming: third-party
---

## _SET_PED_BLACKBOARD_FLOAT

```c
// 0xB0141D42BC83F724
void _SET_PED_BLACKBOARD_FLOAT(Ped ped, int tmp, float value, int removeTimer);
```

The game's scripts call it like this:

* `_SET_PED_BLACKBOARD_FLOAT(ped, tmp, 0.0, -1)`

## Parameters

* **ped**:
* **tmp**:
* **value**: Values the game's scripts pass: `0.0`, `2f`, `30f`, `5f`, `4f`, `0.1f`
* **removeTimer**: Values the game's scripts pass: `-1`
