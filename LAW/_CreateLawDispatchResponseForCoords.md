---
ns: LAW
naming: third-party
---

## _CREATE_LAW_DISPATCH_RESPONSE_FOR_COORDS

```c
// 0x5B81B0768A340DF4
int _CREATE_LAW_DISPATCH_RESPONSE_FOR_COORDS(Ped playerPed, Vector3 pos, int dispatchResponseHash, int itemset, Hash p4, int p5, BOOL p6);
```

The game's scripts call it like this:

* `_CREATE_LAW_DISPATCH_RESPONSE_FOR_COORDS(playerPed, pos, 0x325527AC, 0, AGGRESSIVE, p5, 0)`

## Parameters

* **playerPed**:
* **pos**:
* **dispatchResponseHash**: Values the game's scripts pass: `0`, `0x417B6002`, `0x325527AC`, `0x1EA473DC`
* **itemset**: Values the game's scripts pass: `0`
* **p4**: Values the game's scripts pass: `0`, `0x706CFAEF`, `AGGRESSIVE`, `NonLethalPursuit`, `0x11CA4541`
* **p5**:
* **p6**:
