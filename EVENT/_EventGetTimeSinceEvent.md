---
ns: EVENT
naming: third-party
---

## _EVENT_GET_TIME_SINCE_EVENT

```c
// 0x916B012A395823AB
int _EVENT_GET_TIME_SINCE_EVENT(Entity entity, Hash eventType, int p2, int p3);
```

The game's scripts call it like this:

* `_EVENT_GET_TIME_SINCE_EVENT(entity, 32, 0, 0)`

## Parameters

* **entity**:
* **eventType**: Values the game's scripts pass: `32`
* **p2**: Values the game's scripts pass: `0`
* **p3**: Values the game's scripts pass: `0`
