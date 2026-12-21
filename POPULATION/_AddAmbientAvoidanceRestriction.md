---
ns: POPULATION
naming: third-party
---

## _ADD_AMBIENT_AVOIDANCE_RESTRICTION

```c
// 0x6B1BD1794A92BE59
void _ADD_AMBIENT_AVOIDANCE_RESTRICTION(int volume, Hash includeFlags, int excludeFlags, Hash p3, Hash p4, Hash p5, int p6, BOOL p7);
```

The game's scripts call it like this:

* `_ADD_AMBIENT_AVOIDANCE_RESTRICTION(volume, 0x1FFFFE00, 0, 0, 0, 0, 0, 0)`

## Parameters

* **volume**:
* **includeFlags**: Values the game's scripts pass: `0x1FFFFE00`, `0x20000`, `0x201FF`, `0x40000`, `32256`, `0x500000`
* **excludeFlags**: Values the game's scripts pass: `0`, `0x2000000`, `0x40000`
* **p3**: Values the game's scripts pass: `0`
* **p4**: Values the game's scripts pass: `0`
* **p5**: Values the game's scripts pass: `0`
* **p6**: Values the game's scripts pass: `0`, `16`, `5`
* **p7**: Not read; pass 0.
