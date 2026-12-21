---
ns: TASK
naming: corroborated
---

## TASK_GO_TO_COORD_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD

```c
// 0xE14CCE035AAAB87F
void TASK_GO_TO_COORD_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD(Ped ped, Vector3 goToLocation, Vector3 focusLocation, float distanceToStopAt, float noRoadsDistance, int unkFlag, int aimingFlag, Hash firingPattern);
```

The game's scripts call it like this:

* `TASK_GO_TO_COORD_AND_AIM_AT_HATED_ENTITIES_NEAR_COORD(ped, goToLocation, focusLocation, 1.65f, 8f, 1026, 0, 0)`

## Parameters

* **ped**:
* **goToLocation**:
* **focusLocation**:
* **distanceToStopAt**: Values the game's scripts pass: `2f`, `3f`, `1.5f`, `2f`, `1.65f`, `1f`
* **noRoadsDistance**: Values the game's scripts pass: `0.5f`, `2f`, `0.75f`, `5f`, `10f`, `8f`
* **unkFlag**: Values the game's scripts pass: `1026`, `2`, `0`, `1027`, `514`, `3`
* **aimingFlag**: Values the game's scripts pass: `68`, `4`, `64`, `0`, `196`, `128`
* **firingPattern**: Values the game's scripts pass: `FIRING_PATTERN_BURST_FIRE`, `FIRING_PATTERN_FULL_AUTO`, `0`, `FIRING_PATTERN_SLOW_SHOT`, `0x1F041A21`
