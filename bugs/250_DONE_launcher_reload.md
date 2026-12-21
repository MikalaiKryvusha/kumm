# Bug 250 · Reload could retain an old installation choice

**Status:** Fixed in 663b228. **Severity:** S2. [Window test](../testcases/tools/komp247.cs).
**Reproduction:** Set a paused selection in the live form on the first release, change Shipping on a disposable copy, return a different tag on the next feed read. Verify whether the original choice can run.
**Expected:** A new release requires a refreshed summary and setup. **Observed:** The previous choice remained and processing UI events took up to 223 ms. The capture-only mode inflated that number and was excluded from both measurements.
**Cause and fix:** Reload retained a selection and called Describe on the form thread. Forget the paused selection on reloading metadata, bind setup to the shown offer, refresh the game metadata on the worker and check whether the original selection is still current. Programmatic cancellation, opening setup and stale update clicks were rechecked. An unchanged transfer may need a new setup confirmation after an explicit F5. Retained downloaded data are still reusable.
