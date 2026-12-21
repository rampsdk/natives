---
ns: TASK
naming: verified
---

## TASK_START_SCENARIO_IN_PLACE_HASH

```c
// 0xEDD6EAB0ADB4ABC9
void TASK_START_SCENARIO_IN_PLACE_HASH(Ped ped, Hash scenarioType, int duration, BOOL playEnter, Hash conditional, float heading, BOOL p6);
```

Plays a scenario type where the ped stands. Measured in game: the scenario starts from the standing ped, so a seat scenario plays in the air. To replay a scenario another ped settled in, use `TASK_START_SCENARIO_AT_POSITION` at that ped's position.

The game's scripts call it like this:

* `TASK_START_SCENARIO_IN_PLACE_HASH(ped, 0x240964F6, 0, 1, 0, -1f, 0)`

## Parameters

* **ped**:
* **scenarioType**:
* **duration**: Values the game's scripts pass: `0`, `-1`, `30`, `5000`, `2500`, `3000`
* **playEnter**:
* **conditional**:
* **heading**: Values the game's scripts pass: `-1f`, `0.0`, `0.3f`, `1f`, `0.5f`, `1.5f`
* **p6**:
