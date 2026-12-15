# Deployment and security checklist

## Status
Local FastAPI prototype tested via its HTTP test client, with static interface and Docker recipe. The project operator reported successful Windows UI browser smoke testing after a responsive CSS correction on 15 December 2026. Container execution, external penetration testing, load testing, accessibility audit, independent scoring validation and field trials have not yet been completed. Do not present this as production-certified software.

## Safe deployment for supervised pilot
- Host inside an approved controlled network; default local command binds to 127.0.0.1. For Docker the container listens internally on 8000 and the example maps only localhost.
- Add an organization-approved reverse proxy with TLS, SSO and role-based access, rate limits, request limits, timeout and resource limits before shared use. No built-in authentication, tenant isolation or persistence is implemented.
- Use a pinned and scanned dependency set and update on vulnerability findings; direct requirements are pinned, transitive dependencies are not fully locked. Verify licenses and audit packages in CI. Build and test the image in the target environment.
- Use synthetic or de-identified content only. The app sends no information to external models and does not persist assessment data on the server. It temporarily processes inputs in memory. User downloads are responsibility of the organization. No client storage, telemetry or external font/assets in application UI.
- Review proxy and hosting logs for data leak risks; disable request bodies and query-string logging. Do not expose the service on a public IP with sensitive data. Security headers provided are basic; configure CSP, HTTPS, access controls and abuse protection separately.
- Reviewer-confirmed status is self-declared by an authorized assessor, not identity-bound. In pilot define assessment role, second-person review, approval and evidence retention. In production add identity-bound audit trails, retention policy, change control and role separation.
- Confirm sector suitability, define a measurement period, interview the enterprise, and obtain evidence permission. Treat recommendations as suggestions; obtain management approval and budget review.
- Test API and UI on desktop and mobile; check invalid inputs, concurrent requests, exports and import, assistive technology, security tests, backup/retention (if persistence added) and resource utilization under expected load.
- Set operational owners, review process and support channel. Establish release versioning and rollback. Do not use high-consequence decisions before validation.

## Optional browser verification
Install Playwright and browser on a development machine:
```bash
pip install playwright
playwright install chromium
python -m uvicorn innovate360.app:app --host 127.0.0.1 --port 8765 --no-access-log
# separate terminal
python tests/browser_smoke.py
```
The smoke test generates screenshots from synthetic data only. Optional `CHROMIUM_PATH` specifies an installed browser. The operator reported a successful Windows run after the CSS correction. See [browser test evidence](BROWSER_VALIDATION.md). The authoring environment could not launch Chromium; the final versioned release candidate still requires a repeat smoke test.

## Public visibility
Use public GitHub for source and synthetic examples only. Share a synthetic demo, technical report, and independent field findings when available. If publishing a public demo, either restrict it to fabricated data or display clear consent and privacy controls; the current stateless app does not have authenticated data governance. Use an institution-approved hosting provider. No proprietary pitch-deck content or company evidence is included.
