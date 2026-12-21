---
ns: VEHICLE
naming: verified
---

## SET_VEHICLE_ENGINE_HEALTH

```c
// 0x74B9AB107423A466
void SET_VEHICLE_ENGINE_HEALTH(Vehicle p0, float p1);
```

Measured in game: what `GET_VEHICLE_ENGINE_HEALTH` reads back is `(value - 0.8) / 0.2`; to read back `h`, set `0.8 + 0.2 * h`. Ignored on an invincible vehicle.

## Parameters

* **p0**:
* **p1**:
