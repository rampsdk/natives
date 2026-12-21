---
ns: LAW
naming: corroborated
---

## SUPPRESS_CRIME_THIS_FRAME

```c
// 0x2A828C7687AE881B
void SUPPRESS_CRIME_THIS_FRAME(Ped playerPed, Hash crimeType, int p2, int p3, int p4);
```

The game's scripts call it like this:

* `SUPPRESS_CRIME_THIS_FRAME(playerPed, CRIME_EXPLOSION, 0, 0, -1)`

## Parameters

* **playerPed**:
* **crimeType**: Values the game's scripts pass: `CRIME_EXPLOSION`, `0xD5074FA`, `0xD149A561`, `CRIME_DANGEROUS_DRIVING`, `CRIME_DISTURBANCE`, `0x6F89DCE7`
* **p2**: Values the game's scripts pass: `0`, `2`, `3`, `5`, `1`, `4`
* **p3**: Values the game's scripts pass: `0`
* **p4**: Values the game's scripts pass: `-1`
