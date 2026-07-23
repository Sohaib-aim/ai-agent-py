import os

def write_file(working_directory: str, file_path: str, content: str)->str:
    try:
        absolute_path = os.path.abspath(working_directory)
        complete_path = os.path.join(absolute_path, file_path)
        target_dir = os.path.normpath(complete_path)

        valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

        if not(valid_target_dir):
            print(f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory')
            return
        
        if os.path.isdir(target_dir):
            print(f'Error: Cannot write to "{file_path}" as it is a directory')
            return

        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        with open(target_dir, 'w') as file:
            file.write(content)
            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
            return
    except:
        raise Exception("Error: some error occured.")