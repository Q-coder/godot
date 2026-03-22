# Flight simulator build configuration for Godot 4.6
# Double-precision floats are essential for flight simulation
# to avoid floating-point jitter at large world coordinates.

# 64-bit float precision (the key setting for flight simulation)
precision = "double"

# macOS: native Metal rendering (no MoltenVK overhead)
metal = True
vulkan = False

# Performance optimizations
optimize = "speed"
lto = "thin"
