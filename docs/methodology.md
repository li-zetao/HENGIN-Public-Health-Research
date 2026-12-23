# Reading the evidence

The eight core fields are mortality and the first seven predictors in the [dictionary](data_dictionary.md). Complete-case correlations between PM2.5 and mortality were 0.326 in each panel after rounding. Locations with sparse physician reporting are less likely to enter the model. The full grid and the analysis sample answer different questions.

## Sodium and geographic variation

The 2010–2020 exposure series has 2,244 unique location–years across 204 locations. A weighted mean uses both-sex population exposure in 15 age groups. Combining 95–99 and 100+ before matching the 95+ intake avoids double counting. A changing age distribution can change the aggregate even with stable age-specific intake.

In the annual pairwise sample, the correlation of location means was −0.124 across 194 locations. After removing location and calendar-year effects from both series, the residual correlation was +0.071 across 1,940 rows. A regression across countries therefore cannot stand in for change within a country.

The historical extended analysis reported a pooled sodium–obesity interaction of −0.27 (95% interval −2.33 to 1.78). The sodium–smoking interaction was positive between locations (3.88, 1.73 to 6.03) but imprecise within locations (−3.38, −74.79 to 68.04). These exploratory estimates depend on the sample and specification. Multiple comparisons, correlated predictors and shared source models limit interpretation.

## Scope of verification

The historical panel, statistical and modeling scripts were rerun in an isolated copy. The compact code here implements exposure assembly and the primary annual prediction comparison. It does not reproduce the original competition report, historical regression tables, time holdouts, policy scenarios or atlas graphics. Those analyses require the archived workflows and their versioned inputs.
