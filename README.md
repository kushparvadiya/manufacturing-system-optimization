# Manufacturing system optimization

## Problem and scope
Design a manual pen assembly line for 1,100 pens per shift using purchased components. Compare a three-station baseline with a four-station alternative. The boundary is assembly, inspection and packing; upstream component fabrication is excluded.

## Data and Methods Disclosure
This is an AI-assisted personal academic design study. All inputs are synthetic engineering assumptions, not public or observed factory data. Task times are illustrative manual handling durations; no suitable plant-specific dataset was used. The model does not represent an actual company.

## Results
Theoretical capacity increases from 840 to 1260 pens per shift (50%). Line efficiency rises from 77.8% to 87.5%. Across 100 paired simulated shifts, average good output is 829.98 versus 1239.98. The model starts empty, assumes unlimited buffers and raw materials, and uses independent lognormal task durations with fixed seeds. Final inspection rejects are discarded; rework is excluded.

## Engineering economics
Ideal demand-capped sales increase by 260 pens. Incremental labor is $176 per shift; ideal net gain is $58, giving 34.48 shifts payback. Using simulated good output and demand-capped mean sales, estimated gain is $67.02 per shift, payback 29.84 shifts and three-year NPV $39,665.96. NPV discounts annual net gains and subtracts the initial investment. Taxes, maintenance, ramp-up and working capital are excluded.

![Capacity](figures/capacity.png)

## Reproduce
```bash
python -m pip install -r requirements.txt
python -m src.model
python -m src.draw
python -m pytest -q
```

## Repository map
- data: assumptions and inputs
- src: simulation and drawings
- excel: live analytical workbook
- cad: schematic DXF layouts
- figures: diagrams and charts
- reports: technical report and executive summary
- results: simulation outputs
- tests: model checks

## Limitations
The schematic 12 m by 5 m layouts show input, workstations and output; they are not certified facility drawings. Inspect writing function and assembly integrity before packing. Track defects by type, cycle times and daily good output. Use adjustable work surfaces, short reaches and clear aisles; verify ergonomic and safety requirements on site. Pilot the fourth station before investment, measure actual task times, downtime, yield and demand, and obtain supplier and equipment quotations.
