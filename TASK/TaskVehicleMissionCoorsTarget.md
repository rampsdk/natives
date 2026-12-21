---
ns: TASK
naming: corroborated
---

## TASK_VEHICLE_MISSION_COORS_TARGET

```c
// 0x88CE073C0F50DF55
void TASK_VEHICLE_MISSION_COORS_TARGET(Ped ped, Vehicle vehicle, Vector3 coords, int missionType, float cruiseSpeed, Hash drivingFlags, float targetReachedDist, float straightLineDist, BOOL driveAgainstTraffic);
```

Same signature as in the previous game of the series.

The game's scripts call it like this:

* `TASK_VEHICLE_MISSION_COORS_TARGET(ped, vehicle, coords, 33, 15f, 0x100014, 8f, 6f, 1)`

## Parameters

* **ped**:
* **vehicle**:
* **coords**:
* **missionType**: Values the game's scripts pass: `4`, `19`, `26`, `8`, `33`, `5`
* **cruiseSpeed**: Values the game's scripts pass: `15f`, `10f`, `20f`, `40f`, `28f`, `0.0`
* **drivingFlags**: Values the game's scripts pass: `0`, `0x820000`, `0x10C007`, `0x100014`, `0x109034`, `4132`
* **targetReachedDist**: Values the game's scripts pass: `5f`, `4f`, `15f`, `10f`, `100f`, `8f`
* **straightLineDist**: Values the game's scripts pass: `15f`, `0.5f`, `5f`, `35f`, `2f`, `6f`
* **driveAgainstTraffic**:
