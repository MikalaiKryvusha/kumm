# MoreQuickKeys can replay the previous command on an empty slot

Priority high. [Reproduction and acceptance](../testcases/reports/komp040_kiss78.md). Confirmed by replaying the shipped Lua in a VM. An empty first slot queues nil, an empty slot following a valid selection can replay it. Check the real additional keys before accepting the fix. This is separate from the native wheel.
