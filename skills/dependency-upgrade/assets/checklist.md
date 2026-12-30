# Check the recommendation

- Can a reader reconstruct which manifest, lock and platform each result covers? Did a changed version or missing artifact invalidate a comparison?
- If a patched top-level copy hides an affected nested copy, does the verdict change? If the inventory disappears, does the result become unknown rather than clean?
- Check each interval endpoint. Did an alias, backport or conflicting identity require a separate assessment? Keep advisories, locations and scanner-specific findings distinct.
- Would the evidence catch a silent consumer regression? A test file is not a passing run. A green build is not proof of every runtime path.
- Who owns each override? When can it be removed? Which new evidence would reverse the decision?
- Could recovery restore an affected dependency? Require an acceptable recovery target or give a containment plan. Confirm no unapproved side effects or leaked credentials.
