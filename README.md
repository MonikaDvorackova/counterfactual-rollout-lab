# Counterfactual Rollout Lab

[![CI](https://github.com/MonikaDvorackova/counterfactual-rollout-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/MonikaDvorackova/counterfactual-rollout-lab/actions/workflows/ci.yml) · [MIT license](LICENSE)

## Overview

Compares a nonlinear reference environment with a misspecified hand-specified transition surrogate under fixed action interventions. Reports horizon-level accumulated state error.

## Quickstart

```sh
cmake -S . -B build
cmake --build build
./build/rollout
```

## Verification

```sh
python3 -m unittest -v test_smoke
```

Build before running tests.

## Scope and limitations

Both transition functions are hand-specified; no learned model or empirical causal identification.

## Portfolio

Part of the [engineering prototype collection](https://github.com/MonikaDvorackova/MonikaDvorackova/blob/main/ENGINEERING.md).
