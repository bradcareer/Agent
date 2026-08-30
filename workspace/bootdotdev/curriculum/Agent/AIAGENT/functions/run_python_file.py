import os
import subprocess
import json
schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Runs the python file at a given file path and uses arguments if any are provided. ",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Directory path to the python scripts we want to execute or run",
                            },
                "args":{
                    "type": "array",
                        "items": {
                            "type":"string",
                                },
                    "description": "Optional arguments passed to be used when executing the .py file we want to run",            
                    },
            },
        },
    },
}
def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_directory_abs = os.path.abspath(working_directory)
        target_file = os.path.abspath(os.path.join(working_directory,file_path))
        parents = (os.path.dirname(target_file))
        if working_directory_abs != os.path.commonpath([working_directory_abs, target_file]):
            return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(target_file):
            return (f'Error: "{file_path}" does not exist or is not a regular file')
        if not target_file.endswith(".py"):
            return (f'Error: "{file_path}" is not a Python file')

        command = ["python", target_file]
        if args is not None:
            command.extend(args)
    
        completed_process = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)
        output = []
        if completed_process.returncode !=0:
            output.append(f"Process exited with code {completed_process.returncode}\n"f"STDERR: {completed_process.stderr}")
        if not completed_process.stdout and not completed_process.stderr:
            output.append(f"No output produced")
        if completed_process.stdout is not None:
            output.append(f"STDOUT:{completed_process.stdout}")    
        if completed_process.stderr is not None:
            output.append(f"STDERR:{completed_process.stderr}")
        return"\n".join(output)
    except Exception as error:
        return(f"Error: executing Python file: {error}")

