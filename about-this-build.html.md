# About this build

This documentation was built on **2026-12-23 21:08 UTC** from commit e6530c8 on branch master, for **py2api 0.0.6** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.6) is behind the latest release on PyPI (0.0.7): `pip install py2api` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | e6530c8305f8a6cabd3678ae8ba7ac9bcf9574ad |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/py2api     |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/py2api                                                             |
| Run          | 51438139454                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | e6530c8305f8a6cabd3678ae8ba7ac9bcf9574ad (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #006e4b                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.7, newer than the documented version (0.0.6).

## Reproduce

```bash
git clone https://github.com/thorwhalen/py2api && cd py2api
git checkout e6530c8305f8a6cabd3678ae8ba7ac9bcf9574ad
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
