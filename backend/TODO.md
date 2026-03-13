# TODO: Change Backend to Modular Implementation

## Information Gathered
- The backend has two implementations: monolithic in `server.py` and modular in `app/` directory.
- Monolithic (`server.py`) includes full scanner functions (XSS, SQL injection, headers, directory traversal, CSRF), AI analysis, and uses separate `vulnerabilities` collection.
- Modular (`app/`) has basic structure with routes, models, services, core, but scanner only checks for XSS, uses async AI, and stores vulnerabilities in `scans` document.
- To change to modular, update the modular version to include all features from monolithic, fix inconsistencies, and ensure full functionality.

## Plan
- [x] Update `app/services/scanner.py` to include all scanner functions from `server.py` (XSS, SQL injection, headers, directory traversal, CSRF).
- [x] Update `app/services/ai_analysis.py` to use the detailed prompt from `server.py` for better AI analysis.
- [x] Ensure `app/models/vulnerability.py` matches the structure in `server.py`.
- [x] Update `app/routes/scans.py` to use separate `vulnerabilities` collection instead of storing in `scans` document, for consistency with monolithic.
- [ ] Update `app/routes/dashboard.py` to calculate statistics (high_risk_count, etc.) from `vulnerabilities` collection.
- [ ] Add lifespan management to `app/main.py` for logging startup/shutdown.
- [ ] Update `app/main.py` to include root endpoint and any missing middleware from `server.py`.
- [ ] Test the modular implementation to ensure all endpoints work correctly.
- [ ] Optionally, update `server.py` to import and run the modular app, or suggest changing the run command to use `app/main.py`.

## Dependent Files to be Edited
- `app/services/scanner.py`
- `app/services/ai_analysis.py`
- `app/models/vulnerability.py`
- `app/routes/scans.py`
- `app/routes/dashboard.py`
- `app/main.py`
- `server.py` (if needed for entry point)

## Followup Steps
- Run the backend with the modular implementation.
- Test API endpoints for auth, scans, dashboard.
- Verify scanner functions and AI analysis work.
- Check database collections for scans and vulnerabilities.
