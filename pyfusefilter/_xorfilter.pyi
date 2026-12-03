from typing import Any

# The cffi extension is generated at build time. The Python code only calls
# into it; callers of the package never need these names.
lib: Any
ffi: Any
