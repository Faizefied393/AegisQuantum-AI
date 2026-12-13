# AegisQuantum AI

**AI-Assisted Cryptographic Security & Post-Quantum Risk Intelligence**

Discover cryptographic risk. Engineer quantum-ready defenses.

## Overview

AegisQuantum AI is an independent cybersecurity research prototype designed to support enterprise cryptographic discovery, post-quantum security validation, migration prioritization and AI-assisted defensive analysis.

## Product Demonstration

![Enterprise Dashboard](docs/screenshots/08-dashboard.png)

## Business Problem

Organizations must prepare for post-quantum cybersecurity while maintaining operational performance, information confidentiality and business continuity.

## Core Capabilities

- Automated RSA and ECC certificate discovery
- Educational lattice and factorization experiments
- ML-KEM post-quantum key establishment
- ML-DSA digital signature validation
- HKDF and AES-256-GCM authenticated encryption
- Business-driven migration risk prioritization
- Comparative cryptographic performance benchmarking
- Risk sensitivity analysis
- Claude-assisted defensive recommendations
- Automated security testing and container deployment

## Mathematical Research

![Mathematics](docs/screenshots/02-math.png)

## Cryptographic Validation

![Post-Quantum Cryptography](docs/screenshots/03-pqc.png)

## Cryptographic Asset Discovery

![Inventory](docs/screenshots/04-inventory.png)

## Business Risk Intelligence

![Risk Assessment](docs/screenshots/05-risk.png)

## Performance Research

![Benchmarks](docs/screenshots/06-benchmark.png)

## Original Research Contribution

![Sensitivity Analysis](docs/screenshots/09-sensitivity.png)

## AI-Assisted Migration Advisor

![Claude](docs/screenshots/07-claude.png)

## Installation

Requires Python 3.12, uv and Git.

```bash
uv sync --locked
uv run python run_lab.py
uv run streamlit run app.py --server.address 127.0.0.1
```

Claude integration is optional. Configure credentials locally using `.env.example`.

## Security Assurance

![Automated Tests](docs/screenshots/10-tests.png)

![Security Scans](docs/screenshots/11-scans.png)

## Container Deployment

![Docker](docs/screenshots/12-docker.png)

## Continuous Integration

![GitHub Actions](docs/screenshots/13-ci.png)

## Research Documentation

- [Research Report](docs/research.md)
- [Business Case](docs/business-case.md)
- [Security Policy](SECURITY.md)

## Limitations

This project uses synthetic enterprise infrastructure and educational cryptographic experiments. It is not a production cryptographic protocol, comprehensive CBOM, validated cryptographic module or regulatory compliance assessment.

## References

- [NIST Post-Quantum Cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography)
- [NIST FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final)
- [NIST NCCoE Post-Quantum Migration](https://www.nccoe.nist.gov/projects/migration-post-quantum-cryptography)
- [PyCA Cryptography](https://cryptography.io/en/latest/)
- [pqcrypto](https://pypi.org/project/pqcrypto/)
- [Anthropic Developer Documentation](https://docs.anthropic.com/)