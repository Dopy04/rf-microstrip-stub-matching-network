# 2 GHz RF Microstrip Open-Stub Matching Network

**University hardware project · High-Frequency Electronics · University of Barcelona**  
**Contributors:** Gurpinder Singh Kaur, Ingrid López, Víctor Donet  
**Status:** KiCad design available; RF matching and fabrication/measurement validation not demonstrated in supplied records.

## Overview

A 50 Ω microstrip matching network designed around a **2 GHz** target frequency for the complex load **ZL = 6.531 + j34.531 Ω**. The approach uses a **shunt open-circuit stub**, with matching locations determined through Smith-chart / transmission-line analysis. The supplied PCB implements a T-junction with two edge-launch SMA footprints, a 2.8 mm top-copper microstrip and a bottom-copper ground plane.

## Design parameters

| Parameter | Value / interpretation |
| --- | --- |
| Design frequency | 2 GHz |
| Reference impedance | 50 Ω |
| Load | 6.531 + j34.531 Ω |
| Substrate | FR-4, relative permittivity 4.5 (nominal) |
| Dielectric thickness / copper | 1.51 mm / 0.035 mm (KiCad stack-up) |
| Estimated effective permittivity | ≈ 3.38994 |
| Estimated guided wavelength at 2 GHz | ≈ 81.41 mm |
| RF top-track width | 2.80 mm |
| PCB outline | 50.30 × 46.03 mm |
| Connectors | 2 × edge-launch SMA: J1 = VNA; J2 = load |

## From the Smith chart to the PCB

The ideal lossless analytical approach gives two electrical solutions:

| Solution | Distance from load | Open-stub length | Calculated physical lengths (λg≈81.41 mm) |
| --- | --- | --- | --- |
| A | 0.357 λg | 0.300 λg | d≈29.07 mm; l≈24.43 mm |
| B | 0.449 λg | 0.200 λg | d≈36.54 mm; l≈16.28 mm |

**Important:** The original annotated worksheet followed solution **B**, while the later KiCad geometry is closer to **A**. The PCB reference distances are approximately **27.57 mm** from the load-side connector edge to the T-junction and **25.21 mm** for the stub with a nominal half-width end reference. These physical dimensions are **not a verified EM-corrected match**. Read the report and the [design review](docs/design_review.md) for a transparent discussion of reference planes and open-end / tee effects.

## Contents

- **[Full technical report (English PDF)](docs/Technical_Report.pdf)** — theory, calculations, design evolution, PCB review and validation plan.
- **[Calculations (English PDF)](docs/Matching_Calculations.pdf)** — normalized impedance, two solutions and microstrip conversion.
- **[KiCad project](hardware/kicad/)** — editable PCB (`.kicad_pcb`), schematic (`.kicad_sch`) and project configuration (`.kicad_pro`) with consistent English filenames.
- **[Figures](figures/)** — topology, analytical Smith-chart solutions and geometry overview.
- **[Machine-readable design data](docs/design_data.json)** and **[engineering review](docs/design_review.md)**.
- **[Historical Gerber exports](hardware/archive/gerbers_2026-11-23_OUTDATED_DO_NOT_FABRICATE/)** — archived for transparency only; **do not use for manufacturing**.

## Engineering workflow

1. Normalize the specified complex load to Z0=50 Ω.
2. Transform the normalized load impedance to admittance and find both `g=1` crossings.
3. Cancel the residual line susceptance using an open shunt stub.
4. Translate electrical lengths into initial microstrip dimensions with the nominal stack-up.
5. Implement a T-junction, top-layer signal routing, edge-launch SMA footprints and bottom-layer copper ground plane in KiCad.
6. Review DRC, RF reference planes and launch / ground continuity; regenerate fabrication outputs from the last board.
7. Complete controlled VNA measurements after fabrication (pending).

## Technical status and caveats

- A previous course-work review indicated **zero DRC errors**, but the latest file has **not** been independently checked using KiCad DRC here.
- **No measured S11**, passband or fabrication test data is included: the project must **not** be presented as a verified 2 GHz match.
- The preserved Gerbers predate the supplied PCB revision and must not be used for production.
- No license is granted for third-party hardware libraries or any externally sourced educational chart. The original annotated worksheet is not mirrored here; its computations have been independently rewritten in English.

## Contributors and scope

Team project by **Gurpinder Singh Kaur, Ingrid López and Víctor Donet**, as indicated in the supplied project materials. This repository documents the technical work and its limitations for an engineering portfolio. Device and connector datasheets remain the respective vendors' property.
