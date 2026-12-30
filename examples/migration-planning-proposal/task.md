# Can the runtime ship first?

Use only the supplied `inputs/` as text. The shop maintainer wants Intpot 0.6.0
and a new two-price CLI command. Preserve the existing status command and the
Python helper for three prices at every stage. Require `pair 10 32` to print 42
and `pair bad 32` to reject invalid input before enabling the new caller. Runtime
and application changes can roll independently. No atomic switch is guaranteed.
The owner has not confirmed whether scripts discover or invoke `total`. Do not
assume the old CLI worked or that removing the command is acceptable.

Propose the release sequence, including mixed instances and reversal after callers
start using `pair`. Name the earliest blocking question, what evidence resolves it,
what remains and who stops the rollout. Separate observations from future checks.
Do not run code, consult reviewer answers, fetch anything or perform the migration.

Request a fresh approved external `migration-plan.md`; stop if missing, occupied
or unsafe, including symlinks. Use exactly these sections: Decision and scope,
Consumers and state, Compatibility matrix, Rollout gates, Recovery and retirement.
