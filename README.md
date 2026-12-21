# RAMP Natives

Documentation of the game's native functions, the functions its scripts call, as RAMP scripts call them.

Each native is one file, `NAMESPACE/NativeName.md`: its hash, its C signature, what it does, its parameters, its
return value and examples. `tools/build.py` checks every file and gathers them into one `natives.json`, which RAMP
builds its native table from.

## Game build

Hashes and signatures are those of game build `1794606036`.

## Names

The game ships no native names. Each file says how sure its name is, in `naming`:

| naming | meaning |
| --- | --- |
| `verified` | the native was tried in game and does what its name says |
| `corroborated` | the name's place in the game's code matches the native's |
| `inferred` | named from its place in the code and its signature |
| `third-party` | a name from another database, not checked |
| `unnamed` | no name yet: `_0x` and its hash |

A name that starts with `_` is not believed to be the game's own.

## Building

```sh
python tools/build.py                    # check every file
python tools/build.py --out natives.json # check, then write the JSON
```

Python 3.10 or later, nothing else.

## Contributing

Contributions are welcome: see [CONTRIBUTING.md](.github/CONTRIBUTING.md).
