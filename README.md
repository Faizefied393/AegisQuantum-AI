# AegisQuantum AI

**AI-Assisted Cryptographic Security & Post-Quantum Risk Intelligence**

*Discover cryptographic risk. Engineer quantum-ready defenses.*

An independent cybersecurity research prototype that combines cryptographic asset discovery, standardized post-quantum cryptographic operations, quantitative performance research, business-driven migration prioritization and Claude-assisted defensive analysis.

## Executive summary

Organizations preparing for post-quantum cryptography (PQC) need to understand where vulnerable public-key algorithms are used, which assets warrant early migration, and what operational trade-offs replacement algorithms introduce. AegisQuantum AI demonstrates a reproducible approach to these challenges using synthetic enterprise infrastructure.

| Research outcome | Recorded result |
|---|---|
| Cryptographic inventory | 5 synthetic certificates: 3 RSA, 2 ECC |
| Quantum-vulnerable public-key classifications | 5 of 5 |
| Cryptographic validation | ML-KEM shared secrets match; ML-DSA and AES-GCM reject tested tampering |
| Performance research | 600 measured operation cycles across 6 configurations |
| Automated validation | 13 tests passed in recorded local run; Ruff passed |
| Software supply chain | CycloneDX SBOM containing 54 components |
| Illustrative business impact | 200 hours and $12,000 gross labor savings per assessment cycle under stated assumptions |

## Product demonstration

![Enterprise dashboard](docs/screenshots/docs-screenshots-08-dashboard.png)

<details>
<summary>Additional dashboard evidence</summary>

![Dashboard detail 1](docs/screenshots/docs-screenshots-081-dashboard.png)
![Dashboard detail 2](docs/screenshots/docs-screenshots-082-dashboard.png)
![Dashboard detail 3](docs/screenshots/docs-screenshots-083-dashboard.png)

</details>

## Architecture

```mermaid
flowchart TD
    A[Synthetic X.509 certificates] --> B[Cryptographic inventory]
    B --> C[Deterministic risk engine]
    M[Business asset metadata] --> C
    C --> D[Streamlit dashboard and CSV export]
    E[Educational mathematics lab] --> F[JSON research reports]
    G[ML-KEM / ML-DSA / HKDF / AES-GCM] --> F
    H[Performance benchmarks] --> F
    C --> F
    F --> D
    D -->|Optional minimized summary| I[Claude advisory API]
    I -->|Advisory text only| D
```

Cryptographic operations and risk scoring remain independent of the AI advisor. The application does not give Claude access to private keys or authority to modify risk scores.

## Cryptographic research and validation

The mathematics lab explores a bounded two-dimensional lattice and classical factorization of 15 into 3 and 5. These experiments illustrate mathematical concepts; they are not quantum attacks or evidence of practical cryptographic breaks.

![Mathematical experiment](docs/screenshots/docs-screenshot-02-math.png)

The cryptographic lab uses library implementations of standardized algorithms rather than implementing primitives from scratch.

| Operation | Recorded result |
|---|---|
| ML-KEM-768 | Matching shared secrets; 1,184-byte public key; 1,088-byte ciphertext |
| ML-DSA-65 | Valid signature accepted; modified message rejected; 3,309-byte signature; 1,952-byte public key |
| HKDF-SHA256 + AES-256-GCM | Successful encryption/decryption round trip; modified ciphertext rejected |

![Cryptographic validation](docs/screenshots/docs-screenshots-03-pqc.png)

Evidence: [Mathematics report](reports/math.json) · [Cryptographic report](reports/crypto.json).

## Enterprise discovery and migration prioritization

The inventory parses local PEM-encoded X.509 certificates, identifies RSA/ECC public keys and key sizes, and flags unsupported or malformed certificates for review. The risk engine combines this inventory with synthetic business metadata.

![Certificate inventory](docs/screenshots/docs-screenshots-04-inventory.png)

The default priority score is `40 × criticality/5 + 30 × exposure/5 + 30 × min(retention_years/15, 1)`. Scores of 75 or above are HIGH, 40–74.99 MEDIUM, and below 40 LOW. Missing or invalid metadata and unclassified algorithms require REVIEW. This is a custom prioritization model, not a probability of compromise or official NIST scoring standard.

| Synthetic asset | Algorithm | Balanced score | Priority | Confidentiality-focused score |
|---|---|---:|---|---:|
| Finance API | RSA-2048 | 100 | HIGH | 100 |
| Public service | ECC P-256 | 72 | MEDIUM | 53.33 |
| Employee portal | ECC P-256 | 66 | MEDIUM | 56.67 |
| Research archive | RSA-2048 | 60 | MEDIUM | 72 |
| Internal test | RSA-3072 | 16 | LOW | 13.33 |

![Risk assessment](docs/screenshots/docs-screenshots-05-risk.png)

### Sensitivity analysis

Three weighting configurations (40/30/30, 50/20/30 and 30/20/50) evaluate how business objectives influence migration decisions. The research archive moves from fourth to second priority when confidentiality receives greater weight, illustrating the importance of long-lived sensitive information and harvest-now-decrypt-later considerations.

![Sensitivity analysis](docs/screenshots/docs-screenshots-09-sensitivity.png)

Evidence: [Inventory](reports/inventory.json) · [Risk results](reports/risk.json) · [Sensitivity results](reports/sensitivity.json).

## Comparative performance research

Each configuration uses five warm-up executions and 100 measured trials. Signature cycles include key generation, signing and successful verification; key-establishment cycles include key generation and shared-secret validation.

| Algorithm | Trials | Median (ms) | P95 (ms) |
|---|---:|---:|---:|
| X25519 | 100 | 0.0971 | 0.1403 |
| ML-KEM-512 | 100 | 0.0950 | 0.1083 |
| ML-KEM-768 | 100 | 0.1496 | 0.3622 |
| ML-KEM-1024 | 100 | 0.2220 | 0.3466 |
| Ed25519 | 100 | 0.1040 | 0.1248 |
| ML-DSA-65 | 100 | 6.4633 | 8.3121 |

In this WSL2 experiment, ML-KEM-512 had comparable median latency to X25519, ML-KEM-768 had approximately 54% higher median latency, and ML-DSA-65 had approximately 62 times the median latency of Ed25519. These are local full-operation measurements, not matched security levels, production TLS benchmarks or universal performance guarantees.

![Benchmark evidence](docs/screenshots/docs-screenshots-06-benchmark.png)

Evidence: [Benchmark results](reports/benchmark.json) · [Hardware](reports/hardware.txt) · [Dependencies](reports/dependencies.txt).

## AI-assisted migration advisor

The optional Anthropic Claude integration sends only algorithm, score and priority fields from synthetic assets. Its system instructions request standards-aligned defensive recommendations, uncertainty disclosure and human review. Missing configuration or API errors produce an advisory fallback while deterministic results remain available. Prompt instructions are not a guarantee of factual accuracy or prompt-injection resistance.

![Claude advisory evidence](docs/screenshots/docs-screenshots-07-claude.png)

## Business value

The prototype supports cryptographic discovery, assessment, prioritization and laboratory evaluation before a controlled migration pilot. Potential applications include financial services, healthcare, energy, government, cloud infrastructure and security consulting.

| Illustrative assessment scenario | Assumption / estimate |
|---|---:|
| Assets | 1,000 |
| Manual assessment time | 20 minutes per asset |
| Analyst labor cost | $60/hour |
| Assumed time reduction | 60% |
| Potential hours saved | 200 |
| Potential gross savings | $12,000 per assessment cycle |

These are hypothetical gross labor savings, not measured customer outcomes or net ROI. Development, infrastructure, maintenance, migration and AI costs are excluded. See the [business case](docs/business-case.md).

## Quick start

Requires Git, uv and Python 3.12 (Docker optional). From the repository root:

```bash
uv python install 3.12
uv sync --locked
uv run python run_lab.py
uv run streamlit run app.py --server.address 127.0.0.1
```

Open http://localhost:8501. The research pipeline generates synthetic public certificates and JSON reports. No API key is required for the core functionality.

### Optional Claude configuration

```bash
cp -n .env.example .env
chmod 600 .env
```

Edit `.env` locally and set `ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL` to credentials and a supported model available to your account. `ANTHROPIC_WORKSPACE_ID` is optional in the implementation. Never commit credentials or expose them in screenshots. API usage may incur costs.

### Docker

```bash
docker build -t aegisquantum-ai:0.1 .
docker run --rm -p 127.0.0.1:8501:8501 aegisquantum-ai:0.1
```

The Dockerfile installs locked dependencies, runs the research pipeline during the build, uses a non-root application user and defines a health check. For optional Claude access, add `--env-file .env` to the run command.

![Docker deployment evidence](docs/screenshots/docs-screenshots-12-docker.png)

## Security assurance and reproducibility

```bash
uv run python -m pytest -v
uv run ruff check .
```

The recorded local run passed all 13 tests, covering certificate discovery, malformed input, risk validation, missing metadata, ranking, retention limits, sensitivity, mathematics and cryptographic round-trip/tamper checks. The repository includes a GitHub Actions workflow for linting, testing and executing the research pipeline. Remote CI success is not established by this archive.

![Automated tests](docs/screenshots/docs-screenshots-10-tests.png)

Trivy and Gitleaks were used in the project workflow; the archive includes a [CycloneDX software SBOM](reports/sbom.json) with 54 components and scan screenshot evidence. This is not a claim of zero vulnerabilities or a complete cryptographic CBOM.

![Security scanning evidence](docs/screenshots/docs-screenshots-11-scans.png)

## Repository structure

| Module | Responsibility |
|---|---|
| `generate_assets.py`, `inventory.py` | Synthetic certificates and public-key discovery |
| `math_lab.py`, `crypto_lab.py` | Mathematical and cryptographic experiments |
| `risk_engine.py`, `data/assets.csv` | Deterministic migration prioritization |
| `benchmark.py`, `run_lab.py` | Performance measurement and report generation |
| `advisor.py`, `app.py` | Optional Claude advisory and Streamlit dashboard |
| `tests/`, `.github/workflows/ci.yml` | Automated validation |
| `Dockerfile`, `uv.lock` | Reproducible deployment and dependencies |
| `reports/`, `docs/` | Research evidence and documentation |

## Limitations and next steps

- Synthetic local certificates only; no comprehensive network, source-code or enterprise cryptographic discovery.
- Custom risk weights and hypothetical business savings require validation against real organizational requirements.
- The KEM/HKDF/AEAD laboratory is not an authenticated production communication protocol or a FIPS-validated module.
- Local benchmarks do not establish production performance; Claude recommendations require independent review.
- Future work: CycloneDX CBOM export, hybrid TLS pilot, broader discovery, migration policy and compatibility testing, and structured AI evaluation.

## Research documentation and references

[Research notes](docs/research.md) · [Business case](docs/business-case.md) · [Security policy](SECURITY.md) · [Screenshot directory](docs/screenshots/)

- [NIST Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [NIST FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [NIST FIPS 205 — SLH-DSA (future extension)](https://csrc.nist.gov/pubs/fips/205/final)
- [NIST NCCoE PQC Migration](https://www.nccoe.nist.gov/projects/migration-post-quantum-cryptography)
- [NIST SP 800-38D — GCM](https://csrc.nist.gov/pubs/sp/800/38/d/final)
- [RFC 5869 — HKDF](https://www.rfc-editor.org/rfc/rfc5869)
- [PyCA Cryptography](https://cryptography.io/en/latest/) · [pqcrypto](https://pypi.org/project/pqcrypto/)
- [Anthropic developer documentation](https://docs.anthropic.com/)
- [CycloneDX CBOM](https://cyclonedx.org/capabilities/cbom/)
- [Trivy](https://github.com/aquasecurity/trivy) · [Gitleaks](https://github.com/gitleaks/gitleaks)

**Research and educational use only.**