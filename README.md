# Ammonia (Haber-Bosch) Mass Balance Calculator

A Python program that calculates the mass balance of an ammonia plant using the reaction N2 + 3H2 -> 2NH3, with one pass of recycle and purge.

## What it does
- Takes fresh feed (nitrogen and hydrogen) with flow rate and purity
- Finds the limiting reactant and calculates the reactor outlet for a given conversion
- Separates the ammonia product and splits the unreacted gas into recycle, purge and unrecycled streams
- Calculates one recycle pass: fresh feed plus recycled gas going back into the reactor
- Checks nitrogen and hydrogen balances across the reactor
- Prints a performance report: conversion, recovery and recycle ratio

## How to run
1. Install Python 3
2. Download `Mass_balance_calculator_V2.py`
3. Run: `python Mass_balance_calculator_V2.py`
4. Enter the feed details when asked. Type `done` when finished entering materials.

## Inputs
- Material name (Nitrogen or Hydrogen), flow rate in kg/h, purity in %
- Reactor conversion, ammonia recovery efficiency, recycle fractions and purge fraction, all in %

## Limitations
- Mass balance only: no energy balance, reaction kinetics or equilibrium limits
- Conversion is entered by the user, not calculated
- Recycle is solved for one pass only, not to steady state
- Impurities do not circulate in the recycle loop
- Limited input checking: only Nitrogen and Hydrogen are supported

## Planned improvements
- Repeat the recycle loop until it converges to steady state
- Add input validation
- Plot ammonia production against purge fraction
- Compare results with a DWSIM simulation

## Author
First-year B.Tech Chemical Engineering student
