> Surrogate data and hypothesis tests for visibility-graph statistics. A statistic of a visibility graph is meaningful only against a null model.

Source: https://complexsystemsintelligence.github.io/visibgraph/api/surrogates.html

# Surrogates

Surrogate data and hypothesis tests for visibility-graph statistics.

A statistic of a visibility graph is meaningful only against a null model. Surrogates are series that share chosen properties with the original and are random otherwise (Theiler et al., 1992):

- `"shuffle"` keeps the values, destroys all temporal structure (null of an i.i.d. process);

- `"phase"` keeps the power spectrum (linear autocorrelation) of a Gaussian process;

- `"iaaft"` keeps both the values and, approximately, the spectrum (null of a linear Gaussian process observed through a static monotone function; Schreiber and Schmitz, 1996);

- `"block"` keeps short-range structure inside blocks of a given length.

[`surrogate_test()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.surrogate_test.html#visibgraph.surrogates.surrogate_test) compares a statistic of the original series with its surrogate distribution by rank and returns a p-value.

Shuffle, phase, IAAFT and block surrogates; surrogate tests with rank p-values.

## Classes

| [`SurrogateTest`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.SurrogateTest.html#visibgraph.surrogates.SurrogateTest)(statistic, surrogates, ...) | Result of [`surrogate_test()`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.surrogate_test.html#visibgraph.surrogates.surrogate_test). |
|---|---|

## Functions

| [`surrogate`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.surrogate.html#visibgraph.surrogates.surrogate)(y[, method, rng]) | One surrogate series of the given `method`. |
|---|---|
| [`shuffle_surrogate`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.shuffle_surrogate.html#visibgraph.surrogates.shuffle_surrogate)(y[, rng]) | Random permutation of the values. |
| [`phase_surrogate`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.phase_surrogate.html#visibgraph.surrogates.phase_surrogate)(y[, rng]) | Fourier surrogate: the amplitudes of the spectrum kept, the phases randomized. |
| [`iaaft_surrogate`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.iaaft_surrogate.html#visibgraph.surrogates.iaaft_surrogate)(y[, rng, n_iter, tol]) | Iterative amplitude-adjusted Fourier transform surrogate (Schreiber and Schmitz, 1996). |
| [`block_surrogate`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.block_surrogate.html#visibgraph.surrogates.block_surrogate)(y[, rng, block]) | Concatenation of randomly chosen blocks (moving block bootstrap), same length. |
| [`surrogate_test`](https://complexsystemsintelligence.github.io/visibgraph/api/generated/visibgraph.surrogates.surrogate_test.html#visibgraph.surrogates.surrogate_test)(y, statistic, *[, method, ...]) | Rank test of a statistic against surrogate data. |
