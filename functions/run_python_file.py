import os
import subprocess

from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir, target_dir]) == working_dir

        if valid_target_dir is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(target_dir) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if file_path.endswith(".py") is False:
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_dir]
        if args is not None:
            command.extend(args)
        result = subprocess.run(
            command, cwd=working_dir, capture_output=True, text=True, timeout=30
        )

        output_string = []
        if result.returncode != 0:
            output_string.append(f"Process exited with code {result.returncode}")
        if len(result.stdout) == 0 and len(result.stderr) == 0:
            output_string.append("No output produced")
        if result.stdout:
            output_string.append(f"STDOUT: {result.stdout}")
        if result.stderr:
            output_string.append(f"STDERR: {result.stderr}")
        return "\n".join(output_string)

    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a program of choice, executes it",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file of choice to run the program of",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional argument to tweak the function",
            ),
        },
        required=["file_path"],
    ),
)
