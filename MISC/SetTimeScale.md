---
ns: MISC
naming: corroborated
---

## SET_TIME_SCALE

```c
// 0xAF7AB7A9697D509F
void SET_TIME_SCALE(float timeScale);
```

The game applies the smallest of its 7 slow-motion sources; this one is the script source.

## Parameters

* **timeScale**: Values the game's scripts pass: `0.5f`, `0.1f`, `0.25f`, `0.05f`, `0.35f`, `0.6f`
