# Contributing

Some ways to help:

- Describe what a native does
- Name a parameter, or correct its type
- Name an unnamed native
- Add an example
- Try a native in game and mark it `verified`
- Review pull requests

## Format

~~~md
---
ns: VEHICLE
naming: verified
aliases: ["_OLD_NAME"]
---

## GET_VEHICLE_STATE_FLAG

```c
// 0x67AB7A0838693A63
BOOL GET_VEHICLE_STATE_FLAG(Vehicle vehicle, Hash state);
```

Whether one of the vehicle's on/off states is on.

## Parameters

* **vehicle**: The vehicle.
* **state**: The state's hash.

## Return value

Whether the state is on.

## Examples

```lua
local on = natives.GET_VEHICLE_STATE_FLAG(vehicle, 0xC6A2C4F2)
```
~~~

- Files are named in PascalCase after the native, keeping a leading `_`: `GetVehicleStateFlag.md`, `_GetSomething.md`.
  An unnamed native's file is `_0x` and its hash: `_0x7DC679BC88D6D0F1.md`.
- Native names are in UPPER_SNAKE_CASE. A name that is not believed to be the game's own starts with `_`.
- `ns` is the folder the file is in.
- `naming` is one of `verified`, `corroborated`, `inferred`, `third-party`, `unnamed` (see the README).
- The signature is C: `type NAME(type name, ...);`. Use `Ped`, `Vehicle`, `Entity`, `Object` for handles,
  `Hash` for a 32-bit name hash, `Hash64` for a 64-bit model key, `Vector3`, `BOOL`, `int`, `float`, `const char*`,
  and `*` for an address. Some
  files keep the types the game's scripts declare (`int8`, `int64`, `scrObject`, `scrArray`...); `Any` is a value
  whose type is not known.
- An unnamed native is named `_0x` and its hash, and its `naming` is `unnamed`.
- `aliases` lists old names; an alias is never another native's name.
- The `## Parameters` list names every parameter of the signature, in order.
- A `void` native has no `## Return value`.
- Examples are code blocks only, tagged `lua` first, then `js` or `cs` if you like; they must do the same thing.
- Inside a description, use `###` for a heading: `##` starts a new section.
- Write in English, and say what a native does rather than what is unknown about it.

## Renaming

Keep the old name in `aliases`, rename the file to match, and say in the pull request how you found the new name.

## Changing a type

A type change can break scripts. The types follow what the game's code reads: a float stays a float, a handle or a
vector stays two cells, a value never becomes an address. Say in the pull request what you saw in game.

## Before you open a pull request

Run `python tools/build.py`: it must end without errors. The pull request runs it too.

Tell us how you checked your change: the code you ran, what you saw, and where any information comes from.
