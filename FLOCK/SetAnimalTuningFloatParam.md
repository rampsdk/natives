---
ns: FLOCK
naming: third-party
---

## SET_ANIMAL_TUNING_FLOAT_PARAM

```c
// 0x8688DBB03425DD37
void SET_ANIMAL_TUNING_FLOAT_PARAM(Ped animal, int index, float value);
```

The game's scripts call it like this:

* `SET_ANIMAL_TUNING_FLOAT_PARAM(animal, 22, 0.0)`

## Parameters

* **animal**:
* **index**: Values the game's scripts pass: `20`, `21`, `22`, `16`, `6`, `28`
* **value**: Values the game's scripts pass: `0.0`, `-1f`, `0.5f`, `100f`, `50f`
