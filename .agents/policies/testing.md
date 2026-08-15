# Testing Policy

| Level | Purpose |
|---|---|
| Unit | Small code logic |
| Service Integration | Components within one service |
| Contract | API/Event schema and consumer compatibility |
| Cross-Service Integration | Multiple-service collaboration |
| E2E | Complete user/business path |
| Regression | Prevent a reproduced Bug/Incident from returning |
| Scenario | Requirement Acceptance Criteria |

The Issue Plan must name applicable levels and evidence. Bug/Incident fixes should prove the Regression Test fails before the fix. Never delete/skip failures, weaken assertions, hide errors, swallow exceptions, or inflate timeouts to create green results. `NOT_APPLICABLE` requires a recorded reason.
