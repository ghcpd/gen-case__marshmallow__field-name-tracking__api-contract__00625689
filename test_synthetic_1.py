"""Test that Pluck fields correctly serialize and deserialize nested data."""

from marshmallow import Schema, fields


class InnerSchema(Schema):
    name = fields.Str()
    value = fields.Int()


class OuterSchema(Schema):
    item = fields.Pluck(InnerSchema, "name")


class TestPluckFieldRoundtrip:
    def test_pluck_dump(self):
        """Pluck should extract the specified field during serialization."""
        result = OuterSchema().dump({"item": {"name": "hello", "value": 42}})
        assert result == {"item": "hello"}

    def test_pluck_load(self):
        """Pluck should wrap the value in the nested field during deserialization."""
        loaded = OuterSchema().load({"item": "hello"})
        assert loaded == {"item": {"name": "hello"}}

    def test_pluck_dump_none(self):
        """Pluck should handle None values correctly."""
        result = OuterSchema().dump({"item": None})
        assert result == {"item": None}
