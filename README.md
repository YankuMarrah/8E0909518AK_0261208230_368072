# Audi ME7.5 SW0003 XDF definitions

Expanded calibration definitions for the **2004 Audi A4 B6 1.8T AMB**, exact software identity **8E0909518AK / Bosch 0261208230 / 1037368072 / SW0003**.

## Download

- **[Latest expanded XDF — v109](definitions/8E0909518AK_368072_SW0003_expanded-v109.xdf)** — 1,044 data definition views and three retained legacy non-data entries (two patches and one checksum entry). Open the file link, then choose **Download raw file**, or use the [versioned release](../../releases/tag/xdf-v109).
- [Original community XDF](legacy/8E0909518AK_368072_SW0003.xdf) — preserved byte-for-byte from this repository before reorganization.
- [Open Calibration Suite](https://github.com/YankuMarrah/open-calibration-suite) — separate offline XDF/BIN editor with tables, curves, 3D views, comparisons and undo/redo.

The expanded XDF is a definition, not a tuned BIN. Supply your own matching firmware locally. No firmware BIN, FR PDF, embedded-BIN workbench HTML or private reproduction archive is included.

## Compatibility and verification

The source project reports XML/storage validation, 1,956 exercised runtime fields and 33,070 cells, plus byte-identical clean reproduction of this XDF. **619 legacy fields still have unverified semantics.** Storage support does not prove correct parameter meaning or safe tuning values. Confidence and source qualifications remain inside the descriptions.

**Native TunerPro opening/import is not verified.** An earlier expanded XDF failed to open for the user; file size was a hypothesis, not a demonstrated cause. This repository publishes the authoritative v109 artifact without claiming that the TunerPro issue is resolved. Do not overwrite your working definition until you have checked your tool's behavior.

The reference image used in the source project is 1 MiB, SHA-256 `4ae0cb57b458cf25a4a6a74c0b116e23c01997b8b775a82781299304e09a4c98`. The XDF is not a universal definition for other revisions. No checksum repair, hardware execution or flashing readiness is certified by these repository checks. Retained legacy patches are not a recommendation to apply them.

## What changed in v109

Eight traced E1:08BD axes now display nominal start/model temperature using `X*0.75-48` °C. Stored bytes, addresses, dimensions, ordering and payload equations are unchanged. The signal can come from measured or modeled/conditional sources; it is not guaranteed to be measured coolant temperature or an immutable start latch. Existing axis bytes should not be rescaled in the BIN just because the display units changed.

See [release notes](docs/CHANGELOG.md), [validation summary](docs/validation-v109.json), [file hashes](docs/manifest.json) and [attribution](docs/ATTRIBUTION.md).

## Repository layout

| Folder | Contents |
|---|---|
| `definitions/` | Versioned expanded XDF |
| `legacy/` | Original public community definition |
| `docs/` | Release evidence summary, attribution and hashes |
| `tools/` | Dependency-free public-artifact validator |

Run `python3 tools/validate.py` (Windows: `py -3 tools/validate.py`). These checks establish artifact integrity and XML structure, not native TunerPro behavior. Contributions should explain the exact software identity, storage/axis/formula evidence and confidence; never submit firmware BINs or private documents.
