# Context-Aware Risk Lens Proposal for Purelytics

## Overview

While testing Purelytics across both cosmetic and food categories, I noticed a potential improvement opportunity in the **Risk Lens** feature.

Currently, food products can expose lenses such as **Sensitive Skin**, which appears to be inherited from cosmetic analysis workflows. This creates a mismatch between product category and user context, reducing the perceived value of personalization.

This proposal explores a category-aware Risk Lens system that adapts analysis contexts based on product type and generates more meaningful scores and explanations.

---

## Problem Observed

### Current Behavior

Example:

**Kerala Banana Chips (Food Product)**

Available Lens:

* General
* Sensitive Skin

The "Sensitive Skin" lens is meaningful for cosmetic products but not for food safety evaluation.

In testing, changing lenses often produced little or no meaningful score differentiation, making the personalization layer feel generic.

### Why This Matters

Users expect context-specific insights.

For example:

A user scanning food products may care about:

* Diabetes
* Heart health
* Child safety
* Pregnancy

A user scanning cosmetics may care about:

* Sensitive skin
* Acne-prone skin
* Pregnancy safety

When contexts do not align with the product category, trust in the analysis may decrease.

---

## Proposed Solution

Introduce category-aware Risk Lenses.

### Cosmetic Products

Available Lenses:

* General
* Sensitive Skin
* Pregnancy

### Food Products

Available Lenses:

* General
* Child Safe
* Diabetic
* Heart Health

This ensures the selected lens matches the user's likely intent.

---

## Example User Flow

### Current

Food Product

↓

Sensitive Skin

↓

Minimal score change

↓

Limited personalization value

---

### Proposed

Food Product

↓

Diabetic

Heart Health

Child Safe

↓

Context-specific evaluation

↓

Adjusted score

↓

Targeted Gemini explanation

---

## Example: Kerala Banana Chips

### Product

* Category: Food
* Ingredients:

  * Invert Sugar
  * TBHQ
  * Disodium Inosinate

### General Lens

Score: 68

Explanation:

General food safety assessment.

---

### Diabetic Lens

Score: 57

Reason:

Additional weighting applied to:

* Invert Sugar
* High carbohydrate content

---

### Heart Health Lens

Score: 49

Reason:

Additional weighting applied to:

* Saturated Fat
* Sodium
* Processed additives

---

### Child Safe Lens

Score: 53

Reason:

Additional weighting applied to:

* Artificial additives
* Preservatives
* Flavor enhancers

---


## Gemini Integration

The selected lens can be incorporated into the Gemini prompt.

### Example Prompt

Product Category: Food

Selected Lens: Heart Health

Ingredients:

* Invert Sugar
* TBHQ
* Disodium Inosinate

Focus on:

* Saturated Fat
* Sodium
* Cardiovascular concerns

Generate:

1. Adjusted score
2. Explanation
3. Practical recommendation

This enables explanations to become more personalized without major architectural changes.

---

## Sample Logic

Example lens weighting:

| Lens         | Sugar Weight | Fat Weight | Sodium Weight |
| ------------ | ------------ | ---------- | ------------- |
| General      | 1            | 1          | 1             |
| Diabetic     | 3            | 1          | 1             |
| Heart Health | 1            | 3          | 2             |
| Child Safe   | 2            | 1          | 1             |

Different contexts emphasize different risk factors.

---

## Repository Contents

### risk_lens_engine.py

Prototype scoring engine demonstrating category-aware lens adjustments.

### gemini_explainer.py

Example Gemini integration for generating lens-specific explanations.

### sample_products.json

Sample product data used for testing.

### output_examples.md

Illustrative examples of score changes across different lenses.

---

## Future Extensions

### Food

* Weight Loss
* Low Sodium
* Athlete
* Pregnancy

### Cosmetics

* Acne Prone
* Sensitive Skin
* Pregnancy
* Fragrance Free

### Universal

User profile-driven automatic lens selection.

---

## Conclusion

The Risk Lens concept is already a strong differentiator within Purelytics.

Making lenses category-aware would improve relevance, trust, and personalization while fitting naturally into the current React + Supabase + Gemini architecture.

This proposal demonstrates one possible implementation approach and is intended as a product improvement exploration rather than a production-ready implementation.
