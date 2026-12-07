# Security review (Lab 7)

## Security gates

The CI workflow runs independent gates:
- Bandit SAST: `bandit -r storage/app api-gateway/app -ll`.
- pip-audit SCA: audits both service requirement files.
- Gitleaks: scans the current working tree (`--no-git`) for credentials.
Each command returns a failure status when a finding is present and therefore fails the CI job.

## Reproducible before-scan examples

Run `bash security-demo/run_demo.sh` after installing Bandit, pip-audit, and Gitleaks.
The script creates temporary demonstration fixtures (outside the application source), runs each scanner, and saves logs under `security-demo/output/`. The fixtures are removed automatically. The AWS key in the fixture is a public example key, not a credential.

Expected classes:
- Bandit rule B602: subprocess call with `shell=True`.
- pip-audit: vulnerable pinned dependency `requests==2.19.1`; record the exact advisory/CVE reported by the installed pip-audit database in the report.
- Gitleaks: example AWS access key pattern.

Do not claim an advisory identifier until it appears in the actual pip-audit output. Save reviewed/redacted logs as evidence; never publish real secrets.

## Fixes and prevention

- Replace shell command strings with argument arrays and `shell=False`; validate inputs.
- Upgrade vulnerable dependencies to a supported version, keep dependency constraints reviewed, and run pip-audit on every push/PR.
- Read credentials from environment variables or Kubernetes Secret; do not put real secrets in source, Docker layers, or tracked manifests.
- Keep CI security gates required for merges and review scanner findings rather than suppressing them without justification.

## Kubernetes

The `k8s/` manifests deploy PostgreSQL, Storage, and API Gateway. ConfigMap carries non-sensitive settings; the generated `k8s/secret.yaml` is ignored by Git and supplies database credentials through environment variables. Deployments define readiness/liveness probes and resource requests/limits.

## Evidence to complete on the target machine

Attach actual output from:
- Bandit, pip-audit, and Gitleaks before/after runs.
- CI run URL showing the final green pipeline.
- `kubectl -n lab6 get pods,svc`.
- `curl` to `/health` and the working `/items` endpoint.
- GitFlic commit history showing the actual defect/fix sequence.

The scanner version, exact pip-audit advisory, and actual deployment output are environment-dependent and must be copied from real runs, not fabricated.
