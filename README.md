# AegisQuantum AI
Research prototype for cryptographic inventory, PQC migration prioritization and performance evaluation. Synthetic assets only.

## Quickstart
```bash
uv sync
uv run python run_lab.py
uv run python -m pytest -v
uv run ruff check .
uv run streamlit run app.py --server.address 127.0.0.1
```
Optional Claude: copy `.env.example` to `.env` and configure your own API key and available model. Never commit secrets.

## Research evidence
Add actual measured results and screenshots after execution. See docs/research.md and docs/screenshots/README.md.

## Limitations
Certificate public keys only, not full CBOM or TLS discovery. Custom priority score, not probability of compromise. Toy mathematics is not quantum cryptanalysis. Educational KEM/HKDF/AEAD composition is not an authenticated production protocol. No FIPS validation claim. AI is advisory only. Benchmark cycles differ in operations and security levels.

## References
- https://csrc.nist.gov/pubs/fips/203/final
- https://csrc.nist.gov/pubs/fips/204/final
- https://csrc.nist.gov/pubs/fips/205/final
- https://www.nccoe.nist.gov/projects/migration-post-quantum-cryptography
- https://pypi.org/project/pqcrypto/
- https://cryptography.io/en/latest/
- https://docs.anthropic.com/
