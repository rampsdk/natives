---
ns: TASK
naming: corroborated
---

## TASK_VEHICLE_MISSION_PED_TARGET

```c
// 0x0EA29A856BABAD72
void TASK_VEHICLE_MISSION_PED_TARGET(Ped ped, Vehicle vehicle, Ped pedTarget, int mode, float maxSpeed, Hash drivingStyle, float minDistance, float p7, BOOL DriveAgainstTraffic);
```

The game's scripts call it like this:

* `TASK_VEHICLE_MISSION_PED_TARGET(ped, vehicle, pedTarget, 5, 0.0, 0, 0.0, 0.0, 1)`

## Parameters

* **ped**:
* **vehicle**:
* **pedTarget**:
* **mode**: Values the game's scripts pass: `7`, `8`, `5`, `1`
* **maxSpeed**: Values the game's scripts pass: `37f`, `40f`, `0.0`, `2f`, `10f`
* **drivingStyle**: Values the game's scripts pass: `0x100014`, `0x104087`, `0`
* **minDistance**: Values the game's scripts pass: `-1f`, `0.0`, `1f`, `5f`
* **p7**: Values the game's scripts pass: `-1f`, `0.0`, `10f`
* **DriveAgainstTraffic**:
