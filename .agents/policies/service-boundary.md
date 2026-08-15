# Service Boundary Policy

- Respect existing domain and data ownership verified from documentation and code.
- Do not directly access another service's database, introduce shared-database coupling, bypass API/Event boundaries, or transfer ownership for implementation convenience.
- Treat API/Event schemas, consumers, and producers as explicit Contracts.
- A service-boundary change is a major architecture decision and requires `ASK_HUMAN` plus the applicable RFC/ADR.
- If code and documented ownership differ, gather evidence; update plain drift, but escalate ambiguous intent or architecture conflict.
