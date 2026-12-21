---
ns: WEAPON
naming: verified
---

## GET_CURRENT_PED_WEAPON

```c
// 0x465FE2ABC5781BB4
BOOL GET_CURRENT_PED_WEAPON(Ped ped, Hash* weaponHash, int p2, BOOL p3);
```

Whether the ped holds a weapon, and which. The hash is written in the low 32 bits of a 16-byte slot: pass the address of 16 aligned bytes. Works with `0, false` for the last two.

## Parameters

* **ped**:
* **weaponHash**:
* **p2**:
* **p3**:

## Return value

Whether the ped holds a weapon.
