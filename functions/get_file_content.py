import os

from google.genai import types

from config import MAX_CHARS


def get_file_content(working_directory, file_path):

    working_dir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir, file_path))
    # Will be True or False
    valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

    if valid_target_dir is False:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if os.path.isfile(target_dir) is False:
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_dir, "r", encoding="utf-8") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):  # if this returns "" you were already at EOF
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
            return content
    except OSError as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the information of a file in form of a string",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file of choice to extract the data from",
            ),
        },
        required=["file_path"],
    ),
)
