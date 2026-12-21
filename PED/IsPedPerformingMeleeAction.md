---
ns: PED
naming: corroborated
---

## IS_PED_PERFORMING_MELEE_ACTION

```c
// 0x0667F0282335E6E2
BOOL IS_PED_PERFORMING_MELEE_ACTION(Ped ped, int p1, Hash p2);
```

The game's scripts call it like this:

* `IS_PED_PERFORMING_MELEE_ACTION(ped, 1, 0)`

## Parameters

* **ped**:
* **p1**: Values the game's scripts pass: `1`, `32768`, `4096`, `32`, `128`, `16`
* **p2**: Values the game's scripts pass: `0`, `0xB3F31F5A`, `0xD5A5F395`, `0x6D215063`, `0xC93D70A`, `0x219EB63`
