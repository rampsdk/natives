---
ns: PED
naming: corroborated
---

## COUNT_PEDS_IN_COMBAT_WITH_TARGET_WITHIN_RADIUS

```c
// 0xF54FF834CC94C2DF
int COUNT_PEDS_IN_COMBAT_WITH_TARGET_WITHIN_RADIUS(Ped ped, Vector3 pos, float radius, int flag);
```

The game's scripts call it like this:

* `COUNT_PEDS_IN_COMBAT_WITH_TARGET_WITHIN_RADIUS(ped, pos, 30f, 512)`

## Parameters

* **ped**:
* **pos**:
* **radius**: Values the game's scripts pass: `30f`, `50f`, `40f`, `80f`, `15f`, `2f`
* **flag**: Values the game's scripts pass: `512`, `0`, `0x4000000`, `8`, `1`, `0x25000000`
