# Data dictionary

All inputs are synthetic. No external dataset or license applies.

An eight-hour paid shift includes 60 minutes of breaks and other planned losses, leaving 420 productive minutes. Demand of 1,100 units is chosen to challenge the baseline. A $22 hourly wage, $2,000 equipment investment and $0.90 contribution per sale are illustrative budget inputs. The contribution is after variable product costs, before incremental labor. Purchased parts total $0.48 per pen. A 10% task-time coefficient of variation and 99% final yield illustrate moderate variability and quality losses. Annual operation assumes 250 shifts, a three-year horizon and 10% discount rate.

- tasks.csv: Task (operation name), Assumed seconds (mean duration).
- bom.csv: Component, Quantity per pen, Assumed unit cost USD.
- assumptions.json: minutes (productive minutes), demand (pens/shift), wage (USD/hour), paid_hours, investment (USD), contribution (USD/sale), yield (good fraction), cv (standard deviation/mean), shifts_year, discount (annual rate), years, seed, replications.
- simulation.csv: cv, minutes, scenario, replication (zero-based), completed (units), good (accepted units).
