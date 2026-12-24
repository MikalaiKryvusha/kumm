# Inventory probe blocked the game thread

> ✅ **DONE, a probe of the stand, never in a pack.** The section at the end says how it was verified, the status lines below are history.

Open · developer harness hang · 15 December 02:19 Minsk, Full RU 3f4a09770e26. Observed during diagnosis only.

The probe lookfields in .work/komp112/keys175d/session.lua used ipairs on reflected Items and CurrentPageItemsInventory, then the returned GetInventory(). The first returned a native struct instead of a parameter wrapper. After switching to direct field reads, no acknowledgement in 15 seconds and the process stayed unresponsive. Thread 23524 was running. Last log line preceded the request. No exact instruction established. Do not retry the unbounded enumeration or install that probe. Bound reflected accesses by length and a hard limit. Earlier return-array probes completed.

PID 13356, started 02:15:11, quit attempt failed. Stopped the guarded test process at 02:20 after checking identity and inactive saves. Exit -1. No crash reporter seen. The only changed configuration was the temporary WindowsApplication.Accessibility section in Engine.ini. Preserved the changed file and restored the fresh snapshot. Removed the test-only mod save after matching its hash. 58 original files and 771 installation hashes passed. Check normal startup, inventory access and exit in a new run.

02:29 Minsk. Recovery checked in keys175e with a new guard. Cold startup, repeated inventory lookups and normal exit 0. The bounded probe used the return value of GetInventory only, checked count under 128, then numeric indexes from 1 to count. The 12 rows and their icon names were readable. The unbounded diagnostics are archived and absent from installed code. Verified all 58 files after exit.

## Decisions made without the owner

None recorded in this document.

## ✅ STATUS: DONE (2026-12-24 22:04 +03:00)

- What was done: the unbounded walk over reflected lists is gone, the probe asks by number and stops at 128 rows.
- Where: a probe of the stand, never in a pack.
- How verified: the recovery run of 15 December 02:29 above, and the inventory reads of every later run.
