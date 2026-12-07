import os

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_dict = os.path.abspath(working_directory)
        abs_path = os.path.normpath(os.path.join(abs_dict, file_path))
        isvalid_path = os.path.commonpath([abs_dict, abs_path]) == abs_dict
        if not isvalid_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        max_chars = 10_000
        with open(abs_path, "r") as f:
            file_content = f.read(max_chars)
            if f.read(1):
                file_content += f'[...File "{file_path}" truncated at {max_chars} characters]'
        return file_content
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Shows you and make you get all the file content according to the relative path to the file , it takes file path and return its content with max chars limit 10k!",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to read file from, relative path to the file",
                },
            },
        },
    },
}
