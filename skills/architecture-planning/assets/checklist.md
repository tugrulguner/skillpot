# Challenge the plan before handoff

- Start with the user-visible failure. Could every proposed test pass while the failure still occurs? Add a control that separates those outcomes. For example, an extra, conflicting value may survive a check for presence.
- Find one counterexample to each option. Which hard constraint rules it out? What fact would make the incumbent cheaper and equally safe? Remove speculative work.
- Trace each requirement to a responsible interface, checker, expected result, stage and owner. Trace every new dependency back to a requirement. Flag unsupported edges instead of completing them from memory.
- Follow a failure immediately before and after the first irreversible action. Who can retry? Can the retry duplicate an effect? Who detects partial success? For durable changes check readers, writers, retained history and recovery of intervening writes, not just code downgrade.
- Distinguish an excerpt from a complete inventory and a source check from live behavior. Do not treat a copied observation as independent corroboration. Separate proposed checks, failed setup and observed outcomes.
- Read the report as the person who must say no. Are stop conditions measurable, options reversible where claimed, unanswered questions assigned and authority explicit? Remove sensitive values, unsupported promises and template instructions.
