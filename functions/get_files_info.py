import os

from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir, directory))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir) is False:
            return f'Error: "{directory}" is not a directory'

        list_names = list()
        for name in os.listdir(target_dir):
            full_path = os.path.join(target_dir, name)
            size = os.path.getsize(full_path)
            isit_dir = os.path.isdir(full_path)
            list_names.append(f"- {name}: file_size={size} bytes, is_dir={isit_dir}")
        return "\n".join(list_names)
    except Exception as e:
        return f"Error: {e}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
