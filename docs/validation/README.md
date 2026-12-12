# Battery Knee Lab validation guides

Use these small, synthetic cases to check a calculation before interpreting a battery dataset. Each guide contains the inputs, a worked result and a change to the inputs or assumptions that tests the conclusion. You can work through them with a calculator. The numbers are illustrative and provide no evidence about a particular battery or fleet.

## Start with a complete investigation

- [Where does the curve bend?](../capacity_curve_exercises.md) covers sparse observations, threshold crossings, test conditions and energy estimates.
- [Would this fleet holdout survive a pack swap?](../fleet_holdout_exercise.md) follows vehicle identities, timestamps and warning episodes through an evaluation.

## How to use a focused case

Choose the calculation closest to the decision you need to make. Reproduce the arithmetic first, then try the counterexample. For an implementation comparison, isolate the same stage and keep the units, row order and observation window fixed. The source links identify the version examined. Alternative checks in the guides are proposals for validation and may differ from the implemented calculation.

## Import and preprocessing

- [When two exports disagree about a cycle](cycle-collisions.md) · Resolve a replay and a conflicting measurement without relying on file order.
- [How much of the last decline survives clipping?](capacity-fences.md) · Measure how much terminal decline an outlier fence removes.
- [Can tomorrow’s measurement change yesterday’s feature?](future-sample-test.md) · Check a forecast feature against a future-only perturbation.

## Capacity, energy and fleet summaries

- [A cell gains capacity only on the report](retention-reference.md) · Recover the reference capacity behind a retention ranking.
- [Twenty observations can cover forty cycles](sparse-window.md) · Compare a row lag with a fixed cycle span.
- [Which cycles paid for the post-knee energy total?](energy-attribution.md) · Reconcile an energy total against the sum of the selected discharges.
- [The fleet that improved when two cells disappeared](fixed-horizon-cohort.md) · Bound a cohort result when cells leave before the horizon.
- [How old is the resistance beside the final capacity?](resistance-recency.md) · Determine whether two channel readings form a valid pair.

## Knee detection and label construction

- [A perfectly straight line can pass the drop test](drop-without-bend.md) · Challenge a step detector with uniform fade.
- [A perfect two-line fit with parallel slopes](parallel-segments.md) · Separate a jump in level from a change in slope.
- [Half of a negative slope points the wrong way](negative-slopes.md) · Check the sign of a degradation rule against constant loss.
- [Which way does a diagonal detector look?](diagonal-direction.md) · Trace peak direction and lag on mirror-image curves.
- [Four votes, two abstentions and a misleading tie](agreement-denominator.md) · Separate method coverage from agreement among voters.
- [A knee that moves when the table is renumbered](row-label-invariance.md) · Find a label lookup that depends on the table index.

## Vehicle telemetry

- [The same state of charge reads 0.8% and 80%](soc-unit-contract.md) · Verify unit conversion under different file partitions.
- [The word that joined two charging sessions](charge-vocabulary.md) · Rebuild sessions from an explicit status dictionary.
- [How long did the trace stay above 80%?](threshold-dwell.md) · Compare duration estimates under three interval models.
- [The round trip that vanished from a daily total](hidden-turns.md) · Quantify the usage hidden by a coarser sampling schedule.
- [Two loggers disagree about the charge rate](current-polarity.md) · Reconcile current signs and rate denominators.
- [What can you recover from a minute average?](minute-statistics.md) · Recover observation statistics from compact summaries.

## Forecast evaluation

- [Who was observable at cycle 50?](landmark-population.md) · Define eligibility and the observation cutoff.
- [Does “within 100 cycles” describe an event or an error?](horizon-versus-error.md) · Distinguish an event deadline from timing error.
- [How large must one miss be to change the winner?](loss-crossover.md) · Solve for the miss size that reverses a model ranking.
- [Which vehicle gets six votes?](unit-of-scoring.md) · Compare equal-window and equal-vehicle scoring.
- [Two review slots and three tied forecasts](review-queue.md) · Evaluate a fixed review budget with tied predictions.
- [How wide was the interval that covered every knee?](interval-audit.md) · Check interval width, coverage and miss direction.
- [Four paired results, or only two independent comparisons?](paired-model-check.md) · Enumerate both cell-level and bench-level comparisons.
