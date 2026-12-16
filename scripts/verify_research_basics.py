"""Small reproducible checks of elementary identities; not a Goldbach proof.

Run: python scripts/verify_research_basics.py
Optional: --fetch-sources downloads published PDFs and extracts their text if
pypdf is already installed. No dependencies are installed by this script.
"""

import argparse
import importlib.util
import json
import math
from pathlib import Path
import urllib.request


def check(condition, message):
    """An optimization-safe assertion for this validation script."""
    if not condition:
        raise AssertionError(message)


def is_prime_trial(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def verify(limit):
    if type(limit) is not int or not 6 <= limit <= 10000:
        raise ValueError("Use an integer validation limit from 6 to 10000")
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            for multiple in range(p * p, limit + 1, p):
                sieve[multiple] = False
    check(all(sieve[n] == is_prime_trial(n) for n in range(limit + 1)),
          "sieve and trial division disagree")
    lam = [0.0] * (limit + 1)
    proper_powers = set()
    for p in range(2, limit + 1):
        if not sieve[p]:
            continue
        power = p
        while power <= limit:
            lam[power] = math.log(p)
            if power != p:
                proper_powers.add(power)
            power *= p
    cases = 0
    weighted_cases = 0
    for n in range(4, limit + 1):
        pairs = [(p, n - p) for p in range(2, n - 1)
                 if sieve[p] and sieve[n - p]]
        unordered = sum(p <= q for p, q in pairs)
        diagonal = int(n % 2 == 0 and sieve[n // 2])
        check(len(pairs) == 2 * unordered - diagonal,
              "ordered/unordered count mismatch at N={}".format(n))
        cases += 1
        weighted = sum(lam[m] * lam[n - m] for m in range(1, n))
        prime_only = sum(math.log(p) * math.log(q) for p, q in pairs)
        bound = 2 * math.sqrt(n) * (n.bit_length() - 1) * math.log(n) ** 2
        tolerance = 1e-9 * max(1.0, weighted, prime_only)
        check(-tolerance <= weighted - prime_only <= bound + tolerance,
              "weighted difference bound failed at N={}".format(n))
        count = sum(power <= n for power in proper_powers)
        check(count <= math.sqrt(n) * (n.bit_length() - 1),
              "proper-power count bound failed at N={}".format(n))
        weighted_cases += 1
    check(abs(sum(lam[m] * lam[6 - m] for m in range(1, 6))
               - math.log(3) ** 2 - 2 * math.log(2) ** 2) < 1e-12,
          "N=6 weighted convolution example failed")
    return {
        "status": "passed",
        "range": {
            "min": 4,
            "max": limit,
            "every_integer_in_finite_range": True,
        },
        "primality_crosscheck": "Eratosthenes sieve versus trial division",
        "exact_count_identity_cases": cases,
        "floating_weight_and_proper_power_checks": weighted_cases,
        "scope": "finite implementation checks only; proofs are in the study note",
        "floating_checks_are_not_rigorous_numeric_certificates": True,
    }


def fetch_sources(root):
    folder = root / "references" / "sources"
    folder.mkdir(parents=True, exist_ok=True)
    documents = [
        ("ramare-1995", "https://www.numdam.org/item/ASNSP_1995_4_22_4_645_0.pdf"),
        ("hardy-littlewood-1923", "https://projecteuclid.org/journals/acta-mathematica/volume-44/issue-none/Some-problems-of-Partitio-numerorum-III--On-the-expression/10.1007/BF02403921.pdf"),
    ]
    results = []
    for name, url in documents:
        record = {"name": name, "url": url}
        try:
            pdf = folder / (name + ".pdf")
            if not pdf.exists():
                request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(request, timeout=45) as response:
                    content = response.read()
                if not content.startswith(b"%PDF"):
                    raise ValueError("Response is not a PDF; not saved")
                pdf.write_bytes(content)
            record["pdf"] = str(pdf)
            record["bytes"] = pdf.stat().st_size
            text = folder / (name + ".txt")
            if text.exists():
                record["text_retained"] = str(text)
            elif importlib.util.find_spec("pypdf"):
                from pypdf import PdfReader
                pages = PdfReader(str(pdf)).pages
                text.write_text("\n\n".join(
                    "=== PDF PAGE {} ===\n{}".format(i + 1, page.extract_text() or "")
                    for i, page in enumerate(pages)), encoding="utf-8")
                record["pages"] = len(pages)
                record["text"] = str(text)
            else:
                record["extraction"] = "pypdf is not installed; PDF retained"
        except Exception as exc:
            record["access_error"] = type(exc).__name__ + ": " + str(exc)
        results.append(record)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=500)
    parser.add_argument("--fetch-sources", action="store_true")
    args = parser.parse_args()
    if not 6 <= args.limit <= 10000:
        parser.error("Use a small validation limit from 6 to 10000")
    result = {"checks": verify(args.limit)}
    if args.fetch_sources:
        result["sources"] = fetch_sources(Path(__file__).resolve().parents[1])
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
