"""Examples mypy checks against the installed annotations."""

from pyfusefilter import Fuse8, Fuse16, Xor8, Xor16


def round_trip(keys: list[object]) -> bool:
    filt = Xor8(keys)
    raw = filt.serialize()
    restored = Xor8.deserialize(raw)
    populated = filt.populate(range(len(keys)))
    return (
        restored.contains(keys[0])
        and isinstance(filt.size_in_bytes(), int)
        and populated
        and Fuse8(keys).contains(keys[0])
        and Xor16(len(keys)).populate(keys)
        and Fuse16(1).serialize() is not None
    )
