import os
from config import MAX_CHARS
from google.genai import types



def get_file_content(working_directory, file_path):
    try:

        # 1. Get the Absolute Path of the working directory (e.g., /home/.../calculator)
        working_dir_abs = os.path.abspath(working_directory)

        # 2. Build the Absolute Path to the target file
        target_file_abs = os.path.abspath(os.path.join(working_dir_abs, file_path))

        # 3. SECURITY CHECK: Compare absolute paths
        # This ensures the file is actually INSIDE the working directory
        if os.path.commonpath([working_dir_abs, target_file_abs]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # 4. VALIDATION: Check if it's a real file
        if not os.path.isfile(target_file_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # 5. THE READ
        with open(target_file_abs, 'r', encoding='utf-8') as f:
            content = f.read(MAX_CHARS)
            # Check for truncation
            if f.read(1):
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content




    except Exception as e:
        return f"Error: {str(e)}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(type=types.Type.STRING, description="Relative path of the file to read"),
        },
        required=["file_path"],
    ),
)





