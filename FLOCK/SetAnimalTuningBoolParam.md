---
ns: FLOCK
naming: third-party
---

## SET_ANIMAL_TUNING_BOOL_PARAM

```c
// 0x05A68E78600E1FBD
void SET_ANIMAL_TUNING_BOOL_PARAM(Ped animal, int index, BOOL value);
```

The game's scripts call it like this:

* `SET_ANIMAL_TUNING_BOOL_PARAM(animal, 83, 1)`

## Parameters

* **animal**:
* **index**: Values the game's scripts pass: `83`, `89`, `107`, `27`, `47`, `106`
* **value**:
