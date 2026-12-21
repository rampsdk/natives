---
ns: CAMERA
naming: verified
---

## _SCREEN_FADE_IN_TAGGED

```c
// 0x4CEEDCC24AA10604
void _SCREEN_FADE_IN_TAGGED(int tag, int durationMs, int p2);
```

Fades in, ending the fade out of the same tag. `IS_SCREEN_FADING_IN` is true at once, `IS_SCREEN_FADED_IN` once the
duration is over. Later when another fade is still on, as the game's own while it loads.

## Parameters

* **tag**: The tag of the fade out.
* **durationMs**: Values the game's scripts pass: 0, 250, 500, 1000, 1500
* **p2**: Values the game's scripts pass: always 21
