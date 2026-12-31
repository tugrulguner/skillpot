# Before handing off

- Can an owner locate the first unresolved question and the evidence needed to answer it?
- Are all callers, retained state, ownership gaps and lifespan assumptions visible?
- Does every reachable mixed state have its own result or explicit gap? Are exclusions justified?
- Would an unrelated failure also satisfy the negative control? If so, narrow the check.
- Does each stage start where the previous one ends, with a bounded check and a named stop action?
- After the first new write or caller, can the proposed recovery still serve it? Trace every edge.
- Is retirement blocked until the longest lifetime is known and drain and sign-off are documented?
- Are observations distinct from proposed work, with no secrets, placeholders or implied authorization?
