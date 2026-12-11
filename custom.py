# Flight simulator build configuration for Godot 4.6
# Double-precision floats are essential for flight simulation
# to avoid floating-point jitter at large world coordinates.

import sys

# 64-bit float precision (the key setting for flight simulation)
precision = "double"

# macOS: native Metal rendering (no MoltenVK overhead)
# Windows: Metal is Apple-only; disable to avoid .mm compile errors
if sys.platform == "darwin":
    metal = True
    vulkan = False
else:
    metal = False
    d3d12 = False  # requires extra SDK install; use Vulkan/OpenGL instead

# Performance optimizations
optimize = "speed"
lto = "thin"
