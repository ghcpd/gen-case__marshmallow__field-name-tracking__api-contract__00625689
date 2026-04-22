# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/test_deserialization.py::TestSchemaDeserialization::test_nested_only_basestring tests/test_deserialization.py::TestSchemaDeserialization::test_nested_only_basestring_with_list_data tests/test_schema.py::TestPluckSchema::test_pluck[UserSchema] tests/test_schema.py::TestPluckSchema::test_pluck[user_schema1] tests/test_schema.py::TestPluckSchema::test_pluck_none tests/test_schema.py::TestPluckSchema::test_pluck_with_data_key tests/test_schema.py::TestSelfReference::test_multiple_pluck_self_lambda -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
