---
ns: PAD
naming: corroborated
---

## SET_CONTROL_SHAKE

```c
// 0xECA72F2AB74C7793
void SET_CONTROL_SHAKE(int control, int duration, int frequency);
```

The game's scripts call it like this:

* `SET_CONTROL_SHAKE(0, -1, 200)`

## Parameters

* **control**: Values the game's scripts pass: `0`, `2`
* **duration**: Values the game's scripts pass: `-1`, `10`, `2000`, `50`, `100`, `300`
* **frequency**: Values the game's scripts pass: `1`, `200`, `150`, `50`, `250`, `125`
