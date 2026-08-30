import os
import json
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

def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_directory_abs = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory,directory))  
    if working_directory_abs != os.path.commonpath([working_directory_abs, target_dir]):
        return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    if not os.path.isdir(target_dir):
        return (f'Error: "{directory}" is not a directory')

    results = [] 
    try:
        for name in os.listdir(target_dir):
            full_path = os.path.join(target_dir, name)
            size =  (os.path.getsize(full_path))
            is_dir = (os.path.isdir(full_path))
            results.append((f"- {name}: file_size={size} bytes, is_dir={is_dir}"))
    except OSError as error:
        return(f"Error: {error}")
    return "\n".join(results)

