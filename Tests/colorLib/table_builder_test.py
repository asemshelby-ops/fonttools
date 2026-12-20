from fontTools.ttLib.tables import otTables  # trigger setup to occur
from fontTools.ttLib.tables.otBase import BaseTable
from fontTools.ttLib.tables.otConverters import BaseConverter, UShort
from fontTools.colorLib.table_builder import TableBuilder, TableUnbuilder
import pytest


class WriteMe:
    value = None


def test_intValue_otRound():
    dest = WriteMe()
    converter = UShort("value", None, None)
    TableBuilder()._convert(dest, "value", converter, 85.6)
    assert dest.value == 86, "Should have used otRound"


def test_unbuild_unsupported_converter_message():
    converter = BaseConverter("field", None, None)

    class DummyTable(BaseTable):
        field = 123

        def getConverters(self):
            return [converter]

    with pytest.raises(
        NotImplementedError,
        match="Don't know how unbuild 123 with ",
    ):
        TableUnbuilder().unbuild(DummyTable())
