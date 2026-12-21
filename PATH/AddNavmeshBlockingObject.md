---
ns: PATH
naming: corroborated
---

## ADD_NAVMESH_BLOCKING_OBJECT

```c
// 0x91AFD0A5032A371F
int ADD_NAVMESH_BLOCKING_OBJECT(Vector3 p0, Vector3 p1, float p6, BOOL p7, int p8);
```

The game's scripts call it like this:

* `ADD_NAVMESH_BLOCKING_OBJECT(p0, p1, p6, 0, 24592)`

## Parameters

* **p0**:
* **p1**:
* **p6**: Values the game's scripts pass: `0.0`, `0.688539f`
* **p7**: Not read; pass 0.
* **p8**: Values the game's scripts pass: `7`, `16391`, `8199`, `24583`, `24592`, `8192`
