import os
def get_files_info(working_directory: str, directory: str = ".") -> str:
    abs_path_dict = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path_dict, directory))
    isvalid_path = os.path.commonpath([abs_path_dict, target_dir]) == abs_path_dict
    if not isvalid_path:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    if isvalid_path:
        result: list[str] = ["Result for current directory:"]
        for item in os.listdir(target_dir):
            result.append(f"  -  {item}: file_size={os.path.getsize(os.path.abspath(f"{target_dir}/{item}"))}, is_dir={os.path.isdir(f"{target_dir}/{item}")}")
        return "\n".join(result)


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
