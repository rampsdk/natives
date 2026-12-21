---
ns: PED
naming: third-party
---

## _ADD_SCENARIO_BLOCKING_VOLUME

```c
// 0x1A24ECD6B3C636A5
int _ADD_SCENARIO_BLOCKING_VOLUME(int volume, BOOL p1, int flag);
```

The game's scripts call it like this:

* `_ADD_SCENARIO_BLOCKING_VOLUME(volume, 0, 6)`

## Parameters

* **volume**:
* **p1**: Not read; pass 0.
* **flag**: Values the game's scripts pass: `6`, `71`, `64`, `68`, `16`, `70`
