import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        complete_path = os.path.join(absolute_path, file_path)
        target_dir = os.path.normpath(complete_path)

        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

        if not(valid_target_dir):
            print(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
            return
        
        if not (os.path.isfile(target_dir)):
            print(f'Error: "{file_path}" does not exist or is not a regular file')
            return

        if not (file_path.endswith(".py")):
            print(f'Error: "{file_path}" is not a Python file')
        
        command = ["python", target_dir]
        if (args):
            command.extend(args)

        output = subprocess.run(command, capture_output=True, text=True, timeout=30)
        
        if output.returncode != 0:
            print(f"Process exited with code {output.returncode}")
            return
        if len(output.stdout) == 0 and len(output.stderr) == 0:
            print("No output produced")
            return
        print(f"STDOUT: {output.stdout}")
        print(f"STDERR: {output.stderr}")

        return output

    except error as e:
        raise Exception(f"Error: executing Python file: {e}")

schema_run_python_file = {
  "type": "function",
  "function": {
    "name": "run_python_file",
    "description": "Run a Python file located within the permitted working directory and return its output. Optionally provide command-line arguments to the script.",
    "parameters": {
      "type": "object",
      "properties": {
        "file_path": {
          "type": "string",
          "description": "The relative path to the Python file to execute."
        },
        "args": {
          "type": "array",
          "description": "Optional command-line arguments to pass to the Python script.",
          "items": {
            "type": "string"
          }
        }
      }
    }
  }
}
