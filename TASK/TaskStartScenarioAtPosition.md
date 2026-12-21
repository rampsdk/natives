---
ns: TASK
naming: verified
---

## TASK_START_SCENARIO_AT_POSITION

```c
// 0xCB50C32EB2E09E03
void TASK_START_SCENARIO_AT_POSITION(Ped ped, Hash scenarioType, Vector3 pos, float heading, int duration, BOOL p5, BOOL p6, int p7, float p8, BOOL p9);
```

Plays a scenario type at a position. Measured in game: the position is the scenario's origin, the one `GET_ENTITY_COORDS` gives for a ped settled in it (for a seat, where the seated ped stands). `heading` is in radians, `duration` -1 for ever. Passed `false, true, 0, -1.0, false` after the duration, the ped is placed there at once; which flag does it is not checked. A hash that names no scenario type is ignored: the ped stays as it is.

The game's scripts call it like this:

* `TASK_START_SCENARIO_AT_POSITION(ped, scenarioHash, pos, heading, -1, 0, 0, teleport, 0.0, 0)`

## Parameters

* **ped**:
* **scenarioType**:
* **pos**:
* **heading**: Values the game's scripts pass: `5.43141f`, `-2.33f`, `-2.28656f`, `2.81f`, `-2.65f`, `-1.52f`
* **duration**: Values the game's scripts pass: `0`, `-1`, `10000`, `20000`, `12000`, `0x1D4C0`
* **p5**:
* **p6**:
* **p7**:
* **p8**:
* **p9**:
