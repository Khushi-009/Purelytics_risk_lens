# Context-Aware Risk Lens Proposal

## Problem Observed

While testing Purelytics, I noticed that food products currently expose cosmetic-oriented risk lenses such as "Sensitive Skin". Additionally, switching lenses often produces little or no visible impact on the final score.

This reduces the perceived value of personalization.

## Proposed Improvement

Make Risk Lenses category-aware.

### Food Products

* General
* Diabetic
* Heart Health
* Child Safe

### Cosmetics

* General
* Sensitive Skin
* Pregnancy

## Scoring Logic

Each lens applies different weighting to nutritional and ingredient factors.

Examples:

* Diabetic → prioritizes sugar and sweeteners.
* Heart Health → prioritizes saturated fat and sodium.
* Child Safe → prioritizes additives and preservatives.

## AI Explanation Layer

Gemini can generate lens-specific explanations explaining why a score changes and which ingredients contributed most.

## Expected Outcome

More meaningful personalization, better transparency, and higher trust in recommendations.

