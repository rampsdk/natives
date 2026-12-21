---
ns: TASK
naming: corroborated
---

## TASK_REACT

```c
// 0x6DF1E48F3B3CD3CE
void TASK_REACT(Ped ped, Entity reactingTo, Vector3 pos, Hash p3, float p6, float p7, int p8);
```

The game's scripts call it like this:

* `TASK_REACT(ped, reactingTo, pos, 0x2AE314F7, 3f, 0.0, 4)`

## Parameters

* **ped**:
* **reactingTo**:
* **pos**:
* **p3**: Values the game's scripts pass: `0xE9CB5DE5`, `Default_Angry`, `0x88A2BF5`, `0x8ABF53AE`, `0xDF53FB4D`, `0x60767746`
* **p6**: Values the game's scripts pass: `-1f`, `3f`, `2f`, `1f`, `5f`, `4f`
* **p7**: Values the game's scripts pass: `0.0`, `5f`, `1600f`, `-1f`, `1f`, `7f`
* **p8**: Values the game's scripts pass: `4`, `3`, `1`
