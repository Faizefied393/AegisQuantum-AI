import json
from pathlib import Path

from generate_assets import generate
from inventory import scan
from math_lab import experiment
from risk_engine import prioritize


def save(name, value):
    Path("reports").mkdir(exist_ok=True)
    Path(f"reports/{name}.json").write_text(json.dumps(value, indent=2) + "\n")
    print(name, json.dumps(value, indent=2))


if __name__ == "__main__":
    generate()
    save("math", experiment())
    save("inventory", scan())
    save("risk", prioritize())
    save(
        "sensitivity",
        {
            str(w): prioritize(weights=w)
            for w in [(40, 30, 30), (50, 20, 30), (30, 20, 50)]
        },
    )
    from benchmark import benchmark
    from crypto_lab import encryption_cycle, kem_cycle, signature_cycle

    save(
        "crypto",
        {
            "kem": kem_cycle(),
            "signature": signature_cycle(),
            "encryption": encryption_cycle(),
        },
    )
    save("benchmark", benchmark())
