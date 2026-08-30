import os
import json
schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes to files in a given file path using the content provided.",
        "parameters": {
            "type": "object",
            "required": ["file_path", "content"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The directory we wish to write to",
                            },
                "content": {
                    "type": "string",
                    "description": "The text we want to write to the file given",                },
            },
        },
    },
}
def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_directory_abs = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory,file_path))
    parents = (os.path.dirname(target_dir))
    if working_directory_abs != os.path.commonpath([working_directory_abs, target_dir]):
        return (f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
    if os.path.isdir(target_dir):
        return (f'Error: Cannot write to "{file_path}" as it is a directory')
    try:
        os.makedirs(parents, exist_ok=True)
        with open(target_dir, "w") as file:
            file.write(content)
            return (f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except OSError as error:
        return(f"Error: {error}")

