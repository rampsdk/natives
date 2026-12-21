---
ns: PED
naming: verified
---

## APPLY_DAMAGE_TO_PED

```c
// 0x29C0E72B968EA831
void APPLY_DAMAGE_TO_PED(Ped ped, int damageAmount, int boneId, Ped pedKiller, BOOL p4, Hash p5);
```

Takes `damageAmount` off the ped's health, in the unit of `GET_ENTITY_HEALTH` (measured on a ped with no armour); nothing off an invincible one.

The game's scripts call it like this:

* `APPLY_DAMAGE_TO_PED(ped, damageAmount, 64744, pedKiller, 1, 0x4C9EF866)`

## Parameters

* **ped**:
* **damageAmount**: Values the game's scripts pass: `5`, `10`, `1`, `100`, `12`, `2`
* **boneId**: Values the game's scripts pass: `-1`, `0`, `21030`, `64744`, `11569`, `32915`
* **pedKiller**:
* **p4**:
* **p5**: Values the game's scripts pass: `0x4C9EF866`, `0x402A95E0`
