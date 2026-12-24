---
name: create-and-validate
description: Use when adding a small example program with an exact-output test and validating the change. Loads the create-test-program skill, then the validate skill.
---

# Create and Validate

1. Load the `create-test-program` skill with the skill tool and follow its
   instructions to add the example and its exact-output test.
2. After the example and test are complete, load the `validate` skill with the
   skill tool and follow its instructions to run the checks.
3. Report the outcome using the validation skill's reporting guidance.

Do not duplicate or shortcut the steps from either skill; treat their
instructions as authoritative. If the first skill reports a mismatch or the
example cannot be run cleanly, stop and report it before running validation.
