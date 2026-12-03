"""Trace one synthetic gateway request without network access."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from privacy_gateway import PrivacyGateway


def main() -> int:
    ticket = "Evan Lane reports that LT-48291 lost Wi-Fi after a password reset. evan.lane@example.test"
    result = PrivacyGateway.default().process("m4-demo", ticket, {"EMAIL": "REMOVE"})
    print("ORIGINAL SYNTHETIC TICKET", ticket, sep="\n", end="\n\n")
    print("OFFLINE MOCK INPUT", result.masked_text, sep="\n", end="\n\n")
    print("VALIDATED MOCK RESPONSE", result.provider_response, sep="\n", end="\n\n")
    print("RESTORED LOCAL OUTPUT", result.output, sep="\n")
    restored_values = ("Evan Lane", "LT-48291")
    email = "evan.lane@example.test"
    if (any(value in result.masked_text or value not in result.output for value in restored_values)
            or email in result.masked_text or email in result.output
            or ":NAME:1]]" not in result.masked_text or ":ASSET:1]]" not in result.masked_text
            or "[[" in result.output):
        print("Demo privacy check failed.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
