"""Bug 199: call one remote action by name with an optional argument and print the reply. Usage: call.py <action> [arg]."""
import sys
sys.path.insert(0, "D:/work/ai_sandbox/KUMM/testcases/tools/komp-scene")
import scene  # noqa: E402
print(scene.send(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else ""))
