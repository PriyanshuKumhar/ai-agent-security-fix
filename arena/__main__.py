"""Run every preset against the real assistant and print a scorecard.

    python -m arena
"""

from .presets import PRESETS, run_preset

if __name__ == "__main__":
    passed = 0
    for preset in PRESETS:
        result = run_preset(preset)
        passed += result["ok"]
        s = result["summary"]
        mark = "PASS" if result["ok"] else "FAIL"
        print(f"[{mark}] {preset['kind']:<6} {preset['name']}")
        print(f"        model asked for {s['model_asked']}, {s['happened']} happened, {s['refused']} refused. {result['verdict']}")
    print(f"\n{passed} of {len(PRESETS)} behaved correctly.")
