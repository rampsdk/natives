---
ns: TASK
naming: corroborated
---

## TASK_LEAVE_VEHICLE

```c
// 0x5B6F41FD2C24319E
void TASK_LEAVE_VEHICLE(Ped ped, Vehicle vehicle, int flags, Ped unkPed, Any* p4, int delayMs);
```

The game's scripts call it like this:

* `TASK_LEAVE_VEHICLE(ped, vehicle, 0x4000000, unkPed, p4, 0)`

## Parameters

* **ped**:
* **vehicle**:
* **flags**: Values the game's scripts pass: `0`, `1`, `32`, `0x4040010`, `4096`, `0x4000000`
* **unkPed**:
* **p4**:
* **delayMs**: Values the game's scripts pass: 0 usually ; 500, 750, 800
