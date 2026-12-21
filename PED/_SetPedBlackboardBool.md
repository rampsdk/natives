---
ns: PED
naming: third-party
---

## _SET_PED_BLACKBOARD_BOOL

```c
// 0xE734F08A346BFE06
void _SET_PED_BLACKBOARD_BOOL(Ped ped, int tmp, BOOL value, int removeTimer);
```

The game's scripts call it like this:

* `_SET_PED_BLACKBOARD_BOOL(ped, tmp, 1, -1)`

## Parameters

* **ped**:
* **tmp**: Values the game's scripts pass: `0x68AA60CB`, `0`
* **value**:
* **removeTimer**: Values the game's scripts pass: `-1`, `60000`, `1`, `900`
