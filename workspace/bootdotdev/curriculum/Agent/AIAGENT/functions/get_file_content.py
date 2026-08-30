from config import MAX_CHARS
import os
import json
schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Lists the contents of a given file path in a sprecified directory",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "The location of the file we want the contents of",
                    },
            },
        },
    },
}
def get_file_content(working_directory: str, file_path: str) -> str:
    abs_target_file = os.path.abspath(os.path.join(working_directory,file_path))
    abs_working_directory =  os.path.abspath(working_directory)
    if abs_working_directory != os.path.commonpath([abs_working_directory, abs_target_file]):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(abs_target_file, "r") as file:
            content = file.read(MAX_CHARS)
        
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except OSError as error:
        return(f"Error: {error}")
    return content
   
