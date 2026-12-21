---
ns: PED
naming: third-party
---

## SET_PED_FLEE_ATTRIBUTES

```c
// 0x837128368F5D2EEC
void SET_PED_FLEE_ATTRIBUTES(Ped ped, int attributeFlags, BOOL enable);
```

The game's scripts call it like this:

* `SET_PED_FLEE_ATTRIBUTES(ped, 2, 1)`

## Parameters

* **ped**:
* **attributeFlags**: Values the game's scripts pass: `2`, `128`, `1`, `16`, `32`, `4`
* **enable**:
