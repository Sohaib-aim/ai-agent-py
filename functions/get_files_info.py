import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        complete_path = os.path.join(absolute_path, directory)
        target_dir = os.path.normpath(complete_path)

        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

        if not(os.path.isdir(target_dir)):
            print(f'Error: "{directory}" is not a directory')
            return

        if not(valid_target_dir):
            print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
            return
        else:
            #print(f'Success: "{directory}" is within the working directory')
            print(f'Result for "{directory}" directory')
            for item in os.listdir(target_dir):
                item_path = os.path.join(target_dir, item)
                print(f"- {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}")
            return item
    except:
        raise ValueError("Error: some error occured.")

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
