import inspect
import sys

from pyfusefilter import Fuse8, Fuse16, Xor8, Xor16
from pyfusefilter.pyfusefilter import Buffer


def test_public_signatures():
    for cls in (Xor8, Xor16, Fuse8, Fuse16):
        init = inspect.signature(cls.__init__)
        assert init.parameters["size_or_data"].annotation == "int | Iterable[object]"
        assert init.return_annotation == "None"

        populate = inspect.signature(cls.populate)
        assert populate.parameters["data"].annotation == "Iterable[object]"
        assert populate.return_annotation == "bool"

        contains = inspect.signature(cls.contains)
        assert contains.parameters["item"].annotation == "object"
        assert contains.return_annotation == "bool"

        assert inspect.signature(cls.size_in_bytes).return_annotation == "int"
        assert inspect.signature(cls.serialize).return_annotation == "Buffer"
        deserialize = inspect.signature(cls.deserialize)
        assert deserialize.parameters["buffer"].annotation == "Buffer"
        assert deserialize.return_annotation == cls.__name__


def test_serialize_is_a_buffer():
    filt = Xor8([1, 2, 3])
    raw = filt.serialize()
    assert not isinstance(raw, bytes)
    memoryview(raw)
    if sys.version_info >= (3, 12):
        assert isinstance(raw, Buffer)
    assert Xor8.deserialize(raw).contains(1)
    assert Xor8.deserialize(bytes(raw)).contains(2)
