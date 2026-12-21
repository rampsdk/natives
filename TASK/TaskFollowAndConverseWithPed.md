---
ns: TASK
naming: third-party
---

## TASK_FOLLOW_AND_CONVERSE_WITH_PED

```c
// 0x18C6D4AAB7600333
void TASK_FOLLOW_AND_CONVERSE_WITH_PED(Ped ped, Ped targetPed, BOOL p2, BOOL p3, float p4, float p5, Any* p6, float p7, float p8, float p9, float p10, int p11, Handle p12);
```

The game's scripts call it like this:

* `TASK_FOLLOW_AND_CONVERSE_WITH_PED(ped, targetPed, 0, 0, -1f, -1f, p6, 0.0, 0.0, 1.5f, 2f, 0, p12)`

## Parameters

* **ped**:
* **targetPed**:
* **p2**: Not read; pass 0.
* **p3**: Not read; pass 0.
* **p4**: Values the game's scripts pass: `-1f`, `2f`, `1.5f`, `3f`, `2.5f`, `1.25f`
* **p5**: Values the game's scripts pass: `-1f`, `3f`, `0.25f`, `4f`, `0.5f`, `1.5f`
* **p6**: Values the game's scripts pass: `8`, `32768`, `256`, `1024`, `0x0000000000C10100`, `0x0000000000000680`
* **p7**: Values the game's scripts pass: `0.0`, `-1f`, `0.4f`, `1f`, `0.9f`, `2.3f`
* **p8**: Values the game's scripts pass: `0.0`, `1f`, `-0.3f`, `1.5f`, `-2.5f`, `-0.6f`
* **p9**: Values the game's scripts pass: `1.5f`
* **p10**: Values the game's scripts pass: `2f`, `2f`
* **p11**: Values the game's scripts pass: `0`, `6`, `1`, `5`, `4`, `3`
* **p12**:
