# /// script
# requires-python = ">=3.9"
# dependencies = [
#     "marshmallow",
# ]
# ///
from marshmallow import Schema, fields
from marshmallow.utils import camelcase, kebabcase, pascalcase


class CamelCaseSchema(Schema):
    """Schema that uses camel-case for its external representation
    and snake-case for its internal representation.
    """

    def on_bind_field(self, field_name, field_obj):
        field_obj.data_key = camelcase(field_obj.data_key or field_obj.field_name)


class PascalCaseSchema(Schema):
    """Schema that uses PascalCase for its external representation
    and snake-case for its internal representation.
    """

    def on_bind_field(self, field_name, field_obj):
        field_obj.data_key = pascalcase(field_obj.data_key or field_name)


class KebabCaseSchema(Schema):
    """Schema that uses kebab-case for its external representation
    and snake-case for its internal representation.
    """

    def on_bind_field(self, field_name, field_obj):
        field_obj.data_key = kebabcase(field_obj.data_key or field_name)


# -----------------------------------------------------------------------------


class UserSchema(CamelCaseSchema):
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)


schema = UserSchema()
loaded = schema.load({"firstName": "David", "lastName": "Bowie"})
print("Loaded data:")
print(loaded)
dumped = schema.dump(loaded)
print("Dumped data:")
print(dumped)


class PascalUserSchema(PascalCaseSchema):
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)


pascal_schema = PascalUserSchema()
pascal_dumped = pascal_schema.dump({"first_name": "David", "last_name": "Bowie"})
print("\nPascalCase dumped data:")
print(pascal_dumped)


class KebabUserSchema(KebabCaseSchema):
    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)


kebab_schema = KebabUserSchema()
kebab_dumped = kebab_schema.dump({"first_name": "David", "last_name": "Bowie"})
print("\nkebab-case dumped data:")
print(kebab_dumped)


# --- Using data_key_transform Meta option ---


class MetaCamelUserSchema(Schema):
    """Schema using Meta.data_key_transform instead of overriding on_bind_field."""

    first_name = fields.Str(required=True)
    last_name = fields.Str(required=True)

    class Meta:
        data_key_transform = staticmethod(camelcase)


meta_schema = MetaCamelUserSchema()
meta_loaded = meta_schema.load({"firstName": "Ziggy", "lastName": "Stardust"})
print("\nMeta data_key_transform loaded data:")
print(meta_loaded)
meta_dumped = meta_schema.dump(meta_loaded)
print("Meta data_key_transform dumped data:")
print(meta_dumped)
