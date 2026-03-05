from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file

from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

# 1. The Mapping (The "Switchboard")
function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(function_call, verbose=False):
    # 2. Get Function Name
    function_name = function_call.name or ""

    # 3. Verbose Telemetry
    if verbose:
        print(f"Calling function: {function_name}({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")

    # 4. Unknown Function Check
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # 5. Argument Handling & Shallow Copy
    args = dict(function_call.args) if function_call.args else {}

    # 6. Inject the Working Directory (Hard-coded safety)
    args["working_directory"] = "./calculator"

    # 7. Execute the Function (The ** unpacks the dict into arguments)
    try:
        function_to_call = function_map[function_name]
        function_result = function_to_call(**args)
    except Exception as e:
        function_result = f"Error: {str(e)}"

    # 8. Return the Result Schema
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )


available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ],
)
