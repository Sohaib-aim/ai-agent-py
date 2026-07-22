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
            print(f'Success: "{directory}" is within the working directory')
            return
    except:
        raise ValueError("Error: some error occured.")
