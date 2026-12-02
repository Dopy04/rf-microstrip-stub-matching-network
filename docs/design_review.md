# Engineering review and limitations

This file records what can and cannot be established from the supplied materials (reviewed 2 December 2026).

## Source files inspected

- `hardware/kicad/rf_stub_matching_2ghz.kicad_pcb` — last supplied PCB revision (25 November 2026).
- `hardware/kicad/rf_stub_matching_2ghz.kicad_sch` and `.kicad_pro` — supplied native KiCad design.
- Original annotated two-page Smith-chart derivation provided to the author; **not republished** because it contains a third-party chart template and Catalan-language annotations. Its calculations have been reconstructed in English as new figures and text.
- Older Gerbers and drill files included for provenance under `hardware/archive/gerbers_2026-11-23_OUTDATED_DO_NOT_FABRICATE/`.

## Critical reconciliation

The supplied Smith-chart PDF explains **solution B**: d ≈ 0.449 λg, l ≈ 0.200 λg. However, the supplied PCB geometry is closer to **solution A**: d ≈ 0.357 λg, l ≈ 0.300 λg in the ideal lossless theory. The layout from the previous design discussion used load-edge-to-tee ≈ 27.57 mm and a stub reference length ≈ 25.21 mm, whereas the analytical ideal-A predictions using λg=81.4132 mm are d≈29.07 mm and l≈24.43 mm.

These values are not interchangeable. The apparent disagreement can be affected by reference planes, open-end fringing, connector transition and tee parasitics. **No validated EM simulation or VNA result is available to establish correct RF matching.** The current repository documents a design/prototype, not a measured working match.

## Additional checks before fabrication

1. Reopen the current PCB in KiCad 9 and run full DRC. An earlier review reported zero DRC errors but this has not been re-run on the last supplied PCB file.
2. Inspect connector grounding: the supplied board file contains zero `(via ...)` objects; verify that both SMA ground pads and the bottom plane have a sufficiently low-inductance grounding path. Do not infer grounding continuity solely from a filled zone.
3. Recheck the selected reference planes and equivalent electrical lengths in the presence of the edge-launch SMA connectors and open-end fringe extension.
4. Review the physical tee junction and possible discontinuity / EM effects at 2 GHz.
5. Regenerate Gerbers and drill files **together from the latest board**. The preserved Gerbers are outdated.
6. Fabricate and measure VNA S11 with a documented calibration plane at the input connector. Repeat after any stub trim / adjustment.

## Source-model simplifications

The paper calculations assume lossless 50 Ω transmission lines with an ideal open-ended stub and the load impedance specified at exactly 2 GHz. The FR-4 permittivity and loss tangent are nominal, and no dielectric tolerance, copper-roughness correction, SMA launch model, or EM solver output is supplied. Consequently, no measurement-based return-loss, bandwidth, fabrication yield or insertion-loss result is claimed.
