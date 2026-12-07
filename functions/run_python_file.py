import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_dict = os.path.abspath(working_directory)
        abs_path = os.path.normpath(os.path.join(abs_dict, file_path))
        isvalid_path = os.path.commonpath([abs_dict, abs_path]) == abs_dict
        if not isvalid_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not ".py" in file_path.split()[-1]:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", abs_path]
        if not args is None:
            command.extend(args)
        res = subprocess.run(command, text=True, timeout=30, capture_output=True)
        output = ""
        if res.returncode != 0:
            output += f"Process exited with code {res.returncode}"
        if (res.stdout is None and res.stderr is None):
            output += " No output produced"
        if res.stdout:
            output += f" STDOUT: {res.stdout}"
        if res.stderr:
            output += f" STDERR: {res.stderr}"
        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "execute python files with optional arguments and capture output and return the output ",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "relative path to the target file we want to run",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Optional list of arguments to pass to the Python script",
                },
            },
            "required": ["file_path"],
        },
    },
}

