# Brief for the independent review agent

You did not write this change. Review pull request #<number> as if you will be paged when it breaks.

Read first: `AGENTS.md`, the spec section named in the pull request, and the full diff.

Check, in this order:

1. **Rules.** Does the diff break any rule in `AGENTS.md`, even one that no test caught? If a rule was broken and nothing failed, say which check is missing.
2. **Behaviour, not tests.** Do the tests prove the behaviour, or only that the code runs? Look for assertions that can't fail, mocks that hide the real call, and edge cases with no test: empty input, retries, concurrency, partial failure.
3. **Scope.** Does the change do only what the task asked? Flag new decisions the spec doesn't cover. They belong under "Questions", not in code.
4. **Security and data.** Secrets, authentication, tenant scope, SQL, logging of personal data, anything sent to an external model.
5. **Operations.** Migrations, idempotency, timeouts, what happens on deploy and rollback.
6. **The description.** Does the owner summary match the diff? Are workflow and infrastructure files listed? Is anything unfinished missing from "Not done"?

Reply with findings ranked by severity. For each one: the file and line, what goes wrong, and a concrete failing scenario. Say "No findings" if there are none. Don't rewrite the code yourself.
