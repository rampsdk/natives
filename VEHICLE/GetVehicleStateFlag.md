---
ns: VEHICLE
naming: verified
---

## GET_VEHICLE_STATE_FLAG

```c
// 0x67AB7A0838693A63
BOOL GET_VEHICLE_STATE_FLAG(Vehicle vehicle, int state);
```

Whether one of the vehicle's on/off states is on. The light natives set these states.

States measured in game: `0xC6A2C4F2` headlights, `0xE3A0BAC9` full beam.

## Parameters

* **vehicle**: The vehicle.
* **state**: The state's hash.

## Return value

Whether the state is on.
