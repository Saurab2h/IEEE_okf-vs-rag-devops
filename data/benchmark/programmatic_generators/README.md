# Programmatic Generator Contract

This directory contains all Tier 2 programmatic benchmark item generators.

## Generator Contract

Every generator MUST:
1. Subclass `GeneratorBase` from `generator_base.py`
2. Set a unique `generator_name` class attribute
3. Implement `generate_batch(...)` returning items conforming to `data/benchmark/schema.json`
4. Implement `validate_item(item)` returning a list of error strings
5. Have corresponding unit tests in `tests/test_generators.py`

## Gold-by-Construction Rule

Programmatic items are considered "gold by construction" — i.e., the gold answer is fully determined by the generation logic (e.g., a perturbation that makes a question unanswerable). **No human may mark a programmatically generated item as validated.** Human spot-check only verifies that the gold is correct; it does not substitute for the generation logic.

## Zero-Tolerance Spot-Check Rule (Pre-registered §4.4)

```
IF any error is found in the 10% random spot-check sample:
    → Reject the entire batch
    → Debug the generator
    → Update unit tests to catch the failure
    → Regenerate the batch
    → Run an expanded 20% spot-check before freezing
```

This rule applies to ALL programmatic generators without exception.

## Generators

| File | Description | Gold Rule |
|------|-------------|-----------|
| `generator_base.py` | Abstract base class, schema validator, spot-check protocol | — |
| `perturbation_generator.py` | 4 perturbation templates → 20 unanswerable items | `required_claims=[]` by construction |

## Item ID Convention

```
{set_prefix}-{category_abbrev}-{seq:03d}
dev-una-001  (dev set, unanswerable, item 1)
test-una-001 (test set, unanswerable, item 1)
test-prc-042 (test set, procedural, item 42)
```

## Human Spot-Check Protocol

1. Run the generator: `python data/benchmark/programmatic_generators/perturbation_generator.py`
2. Spot-check output is printed automatically at 10%
3. For each sampled item, verify:
   - Is the question actually unanswerable given the documentation?
   - Is the perturbation meaningful (not trivially the same as the original)?
   - Is `required_claims` correctly empty?
4. Record your time (pre-registered: 5 min/item for Tier 1, spot-check is faster)
5. If any item fails: trigger the zero-tolerance rejection protocol above
