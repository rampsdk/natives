---
ns: LAW
naming: corroborated
---

## REPORT_CRIME

```c
// 0xF787567009FC7988
void REPORT_CRIME(Any crimeReport);
```

To set wanted level N: score = `GET_WANTED_LEVEL_THRESHOLD(N) - GET_WANTED_SCORE(ped)`, crime `0xF4757C90`.

## Parameters

* **crimeReport**: A structure: +0x28 crime hash, +0x2C the player's ped (16 bytes), +0x7C score to add, +0x8C = -1, +0x92 / +0x97 / +0x9A = 1, +0x9D = 0.
