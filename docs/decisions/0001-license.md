# 0001. License: Apache 2.0

Date: 2026-11-29 · Status: accepted

## Context

FileDora needs an open-source license before it is published. The main candidates were MIT and
Apache 2.0, both permissive and widely used.

## Decision

Use the **Apache License 2.0**, with copyright held by jomajoka.

## Consequences

- Apache 2.0 includes an explicit patent grant from contributors, which MIT does not.
- Contributions are accepted under the same license (section 5 of Apache 2.0), so no separate
  contributor agreement is needed.
- A `NOTICE` file carries the copyright line.
- All runtime dependencies use permissive licenses (MIT, BSD, ISC, PSF) except `certifi`
  (MPL-2.0, via HTTPX). MPL-2.0 only applies to changes in certifi's own files, and FileDora uses
  it unmodified, so this is compatible. New dependencies must have their licenses checked.
