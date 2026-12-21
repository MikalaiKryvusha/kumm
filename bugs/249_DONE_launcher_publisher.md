# Bug 249 · Cumulative publisher accepted invalid payloads

**Status:** Fixed in 663b228. **Severity:** S2. [Stand](../testcases/tools/komp165_publish.py).
**Reproduction:** Invert two transport parts or replace one with an equal-length part and keep the original combined digest. Also try invalid destinations. Use standalone and inherited sources.
**Expected:** Refuse staging before exposing the output. **Observed:** All twelve invalid fixtures were staged in 26491d1. The launcher would later reject the payload.
**Cause and fix:** Unit identity and total length did not establish the assembled hash. Stream assembled content in the declared order from the verified staging folder and actual base, and validate catalog destinations. All twelve cases refused, both corrected retries succeeded and the real 0.4.1 replay metadata was identical.
