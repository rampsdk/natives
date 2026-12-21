---
ns: TASK
naming: verified
---

## _GET_SCENARIO_POINT_TYPE_PED_IS_USING

```c
// 0xAA78625DD2FA8E44
int _GET_SCENARIO_POINT_TYPE_PED_IS_USING(Ped ped);
```

The scenario type the ped plays, or `0x6C8555B7` when it plays none. Set from the moment the ped is sent to a scenario, while it still walks there: check `IS_PED_ACTIVE_IN_SCENARIO` to know it is settled.

## Parameters

* **ped**:

## Return value

The scenario type's hash, or `0x6C8555B7` for none.
