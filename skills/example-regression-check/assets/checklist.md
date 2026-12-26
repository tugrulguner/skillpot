# Can this comparison detect the wrong result?

- For each assertion, name an output that would look successful but violate the contract. Change one field in an isolated copy, verify rejection for the intended reason and restore the healthy control. Never inject faults into live customer data.
- For HTTP, inspect status, required headers and complete body. Reject ambiguous duplicate keys at every depth, invalid encodings, malformed JSON and nonstandard numbers where prohibited. Preserve array order and distinguish booleans from integers. Check sanitized errors for disallowed content before discarding any fields. A failed parse must not erase earlier evidence.
- For a file exporter, compare the expected records, order, encoding and final state. Test empty input and simulated write failure in disposable storage. Check whether a previous file survives. Exit zero alone proves none of these.
- For a stateful workflow, define what must persist and reset between versions. Verify recovery independently. Separate a fresh request from connection reuse and a retry from the original attempt.
- Mark an invalid control or unexpected dependency as a block for affected comparisons. Never label a setup refusal a regression solely because its exit is nonzero. A release may correct one case while breaking another.
