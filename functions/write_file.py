import os 

def write_file(working_directory: str, file_path: str, content: str) -> str:
    abs_dict = os.path.abspath(working_directory)
    abs_path = os.path.normpath(os.path.join(abs_dict, file_path))
    isvalid_path = os.path.commonpath([abs_path, abs_dict]) == abs_dict
    if not isvalid_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(abs_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    parent_dir = os.path.dirname(abs_path)
    os.makedirs(parent_dir, exist_ok = True)
    with open(abs_path, "w") as f:
        f.write(content)
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "file path to read the file from, relative to the file path",
                },
                "content": {
                    "type": "string",
                    "description": "String that contains the content you want to write/overwrite the target file with",
                },
            },
        },
    },
}
