"""Finds kit/vizkit.py by walking up from here to the root of the x-graphics-kit folder."""
import os, sys
def kit():
    d = os.path.dirname(os.path.abspath(__file__))
    for _ in range(8):
        if os.path.exists(os.path.join(d, "kit", "vizkit.py")): break
        d = os.path.dirname(d)
    else:
        sys.exit("kit/vizkit.py not found: keep your graphic folders inside the x-graphics-kit folder")
    sys.path.insert(0, os.path.join(d, "kit"))
    import vizkit
    return vizkit
