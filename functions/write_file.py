import os

from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

        if valid_target_dir is False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir) is True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        with open(target_dir, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )

    except Exception as e:
        return f"Error: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the conent of information or result into a file makign it permanent",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Location where you want to have this file writtten",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The conent or infromation you esnt to write",
            ),
        },
        required=["file_path", "content"],
    ),
)
