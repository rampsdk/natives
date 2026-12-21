---
ns: PED
naming: corroborated
---

## SET_IK_TARGET

```c
// 0x903113263CD8863E
void SET_IK_TARGET(Ped ped, int ikIndex, Entity entityLookAt, int boneLookAt, Vector3 offset, int p7, int blendInDuration, int blendOutDuration);
```

The game's scripts call it like this:

* `SET_IK_TARGET(ped, 1, entityLookAt, boneLookAt, offset, 0, -1, -1)`

## Parameters

* **ped**:
* **ikIndex**: Values the game's scripts pass: `1`
* **entityLookAt**:
* **boneLookAt**: Values the game's scripts pass: `-1`
* **offset**:
* **p7**: Values the game's scripts pass: `0`
* **blendInDuration**: Values the game's scripts pass: `-1`
* **blendOutDuration**: Values the game's scripts pass: `-1`
