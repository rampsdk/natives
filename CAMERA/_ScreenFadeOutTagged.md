---
ns: CAMERA
naming: verified
---

## _SCREEN_FADE_OUT_TAGGED

```c
// 0xF9D89F596FC8A650
void _SCREEN_FADE_OUT_TAGGED(int tag, int durationMs, int r, int g, int b, BOOL p5, int p6, int p7);
```

Fades out and stays so until `_SCREEN_FADE_IN_TAGGED` is called with the same tag. `IS_SCREEN_FADING_OUT` is true at once,
`IS_SCREEN_FADED_OUT` once the duration is over.

## Parameters

* **tag**: Any identifier, e.g. `joaat("respawn")` = `0x8544B5A7`; the same one is used for the opposite fade.
* **durationMs**: Values the game's scripts pass: 0, 250, 500, 1000, 1500
* **r**: The fade colour; 0 0 0 is black.
* **g**:
* **b**:
* **p5**: Values the game's scripts pass: 0 usually
* **p6**:
* **p7**: Values the game's scripts pass: always 21
