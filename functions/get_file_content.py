import os

def get_file_content(working_directory: str, file_path: str)->str:
    try:
        absolute_path = os.path.abspath(working_directory)
        complete_path = os.path.join(absolute_path, file_path)
        target_path = os.path.normpath(complete_path)

        is_valid_path = os.path.commonpath([absolute_path, target_path]) == absolute_path

        if not(is_valid_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        MAX_CHARS = 10000

        with open(target_path, 'r') as file:
            file_content = file.read(MAX_CHARS)
            if file.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content
    except:
        raise Exception("Error: some error occured.")

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to read files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
