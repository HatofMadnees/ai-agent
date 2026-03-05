import os
import subprocess
from google.genai import types



def run_python_file(working_directory, file_path, args=None):
    try:


        # 1. Capture the Absolute Paths for the "Check Valve"
        working_dir_abs = os.path.abspath(working_directory)
        # We normalize ONLY for the security comparison
        target_file_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # 2. SECURITY CHECK: Use the ORIGINAL file_path in the error message
        if os.path.commonpath([working_dir_abs, target_file_abs]) != working_dir_abs:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # 3. VALIDATION: Check if it's a real Python file
        if not os.path.isfile(target_file_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file_abs.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python3", target_file_abs]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        # 5. Capture the Exhaust (Telemetry)
        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        if not result.stdout and not result.stderr:
            output.append("No output produced")
        else:
            if result.stdout:
                output.append(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                output.append(f"STDERR:\n{result.stderr}")

        return "\n".join(output)

    except subprocess.TimeoutExpired:
        return "Error: execution timed out after 30 seconds"
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING, description="Relative path of the Python file to execute"),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments",
            ),
        },
        required=["file_path"],
    ),
)
