# Debugging Policy

On failure, capture the exact command and relevant output, identify the first actionable error, reproduce, minimize, classify, and test one explicit root-cause hypothesis at a time. Check environment, dependencies, and recent changes before editing.

After the fix, verify the original failure first, then related unit/module/integration/full checks. A Regression Test is preferred for Bug/Incident repair and must fail before the fix when feasible.

Do not make multiple unrelated changes hoping for a pass. The default budget is three meaningful hypotheses or fix attempts for one root cause; exhaustion requires `NEEDS_DECISION` with evidence and recommendation.
