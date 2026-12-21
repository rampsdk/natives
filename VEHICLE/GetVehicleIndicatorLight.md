---
ns: VEHICLE
naming: verified
---

## GET_VEHICLE_INDICATOR_LIGHT

```c
// 0x72108D977846C5D0
BOOL GET_VEHICLE_INDICATOR_LIGHT(Vehicle vehicle, BOOL left);
```

Whether one of the vehicle's indicators is on: the left one when `left` is true, the right one otherwise. Reads what `SET_VEHICLE_INDICATOR_LIGHTS` sets.

## Parameters

* **vehicle**: The vehicle.
* **left**: True for the left indicator, false for the right one.

## Return value

Whether that indicator is on.
