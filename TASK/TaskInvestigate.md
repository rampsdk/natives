---
ns: TASK
naming: corroborated
---

## TASK_INVESTIGATE

```c
// 0xF2D80404A37AEBAB
void TASK_INVESTIGATE(Ped ped, Vector3 p3, Any p4, int p5);
```

The game's scripts call it like this:

* `TASK_INVESTIGATE(ped, p3, -1, 0)`

## Parameters

* **ped**:
* **p3**:
* **p4**: Not read; pass 0.
* **p5**: Values the game's scripts pass: `0`, `2112`, `72`, `8192`
