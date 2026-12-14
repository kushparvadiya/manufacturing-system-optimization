# Pen Assembly Line Design and Manufacturing System Optimization

## Executive summary

This personal Industrial Engineering case study evaluates a manual pen assembly line designed to meet demand of 1,100 finished pens per shift. The original three-station configuration has a packaging and inspection bottleneck. A four-station alternative redistributes the existing tasks without changing their assumed processing times.

The analytical model estimates a 50% increase in theoretical capacity. Simulation results and an incremental cost analysis support further evaluation of the proposed layout before committing to equipment and labor expenditures.

[Executive summary (PDF)](reports/executive_summary.pdf) · [Technical report (PDF)](reports/technical_report.pdf) · [Excel engineering workbook](excel/engineering.xlsx)

## Problem definition and design inputs

The scope includes assembly, inspection and packing of purchased components. Component fabrication is excluded.

| Design parameter | Assumption |
| --- | ---: |
| Customer demand | 1,100 pens/shift |
| Paid shift | 8 hours |
| Productive time | 420 minutes |
| Labor rate | $22/hour |
| Total assembly work | 70 seconds/pen |
| First-pass acceptance probability | 99% |
| Task-time coefficient of variation | 10% |

The complete inputs are documented in [assumptions.json](data/assumptions.json), the [bill of materials](data/bom.csv) and the [data dictionary](data/data_dictionary.md).

## Manufacturing process

![Pen assembly process flowchart](figures/flow.png)

| Operation | Assumed duration (seconds) |
| --- | ---: |
| Feed barrel | 8 |
| Insert refill | 12 |
| Fit spring | 9 |
| Attach tip | 11 |
| Fit cap | 7 |
| Inspect | 13 |
| Pack | 10 |
| **Total** | **70** |

## Takt time and line balancing

Takt time is available production time divided by customer demand: 420 × 60 / 1,100 = 22.91 seconds per pen. The baseline bottleneck exceeds this target. Moving packing to a separate workstation reduces the maximum station workload.

| Workstation | Baseline tasks | Baseline (s) | Proposed tasks | Proposed (s) |
| --- | --- | ---: | --- | ---: |
| 1 | Feed barrel, insert refill | 20 | Feed barrel, insert refill | 20 |
| 2 | Fit spring, attach tip | 20 | Fit spring, attach tip | 20 |
| 3 | Fit cap, inspect, pack | 30 | Fit cap, inspect | 20 |
| 4 | — | — | Pack | 10 |

Theoretical capacity is productive seconds divided by the bottleneck cycle time, rounded down. Line efficiency is total task time divided by the product of station count and bottleneck cycle time.

## Facility layout

### Baseline: three stations

![Baseline schematic layout](figures/baseline_layout.png)

### Proposed: four stations

![Redesigned schematic layout](figures/redesign_layout.png)

The layouts illustrate material flow from input through assembly to output. The 12 m × 5 m drawings are schematic, not certified facility designs. Editable DXF files are available in the [CAD folder](cad/).

## Production simulation and results

The Python model evaluates 100 paired shifts for the nominal scenario using fixed random seeds and independent lognormal task durations. Each shift starts with an empty line and assumes unlimited buffers and component availability. Rejected units are excluded from good output; rework is not modeled.

| Performance measure | Baseline | Proposed |
| --- | ---: | ---: |
| Workstations | 3 | 4 |
| Bottleneck cycle time (s) | 30 | 20 |
| Theoretical capacity (pens/shift) | 840 | 1,260 |
| Line efficiency | 77.8% | 87.5% |
| Mean simulated completed units | 838.29 | 1,252.19 |
| Mean simulated good units | 829.98 | 1,239.98 |

![Production capacity comparison](figures/capacity.png)

The proposed configuration meets demand on a mean-output basis under the nominal assumptions. This is a modeled estimate, not a guarantee of daily service performance. The simulation also evaluates different processing-time variability and productive shift lengths; see [sensitivity results](results/sensitivity.csv) and [simulation records](results/simulation.csv).

## Engineering economics

The financial comparison limits sales to customer demand and assumes a contribution of $0.90 per additional sale before incremental labor costs.

| Financial measure | Estimate |
| --- | ---: |
| Additional equipment investment | $2,000 |
| Additional labor per shift | $176 |
| Ideal incremental net contribution per shift | $58 |
| Ideal payback | 34.48 shifts |
| Simulation-based incremental net contribution per shift | $67.02 |
| Simulation-based payback | 29.84 shifts |
| Three-year NPV | $39,665.96 |

Payback divides equipment investment by incremental net contribution per shift. NPV assumes 250 shifts annually and a 10% annual discount rate. The simulation-based calculation caps mean good output at demand rather than averaging demand-capped sales for each individual shift. Taxes, maintenance, ramp-up and working capital are excluded.

## Recommendations and limitations

Pilot the fourth station before investing in a permanent redesign. Collect actual task times, demand, downtime, defect rates and equipment quotations. Monitor daily good output, workstation cycle times and defects by category. Verify writing function and assembly integrity, workstation reach distances, adjustable work surfaces and aisle clearance before implementation.

Unlimited buffers, component availability and simplified quality losses limit the model's ability to represent an operating factory. Real observations are necessary to validate throughput and financial feasibility.

## Data and Methods Disclosure

This is a personal academic design case study developed with AI assistance. All process times, costs and operating inputs are synthetic engineering assumptions, not observed factory data. No company partnership, site visit or physical implementation is represented.

## Reproduce the analysis

From the repository root, with Python installed:

```bash
python -m pip install -r requirements.txt
python -m src.model
python -m src.draw
python -m pytest -q
```

The model regenerates simulation outputs, and the drawing script generates engineering visuals. Automated tests check model behavior; see [validation results](results/validation.txt).

## Repository structure

| Directory | Contents |
| --- | --- |
| [data/](data/) | Inputs, bill of materials and data dictionary |
| [src/](src/) | Python simulation and drawing generation |
| [excel/](excel/) | Analytical workbook with live formulas |
| [cad/](cad/) | Schematic DXF layouts |
| [figures/](figures/) | Charts, process flow and layout diagrams |
| [reports/](reports/) | Executive summary and technical reports |
| [results/](results/) | Simulation, sensitivity and validation outputs |
| [tests/](tests/) | Automated model checks |

## License

[MIT License](LICENSE).
