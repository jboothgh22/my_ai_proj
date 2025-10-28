import os
from pathlib import Path
from google import genai
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info", 
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
          },
        ),
    )



def get_files_info(working_directory, directory="."):
    ''' The "working_directory" is the directory we want to work in WITHOUT its
        absolute path. It will be hard-wired here.
        The "directory is the subdirectory to this working_directory.
        '''
    # Absolute path to the working_directory
    #working_directory = "/home/jbplc/workspace/my_ai_proj"
    #print(f"working directory = {working_directory} =================================")
    abs_working_directory = os.path.abspath(working_directory)
    #print(f"abs_working_dir = {abs_working_directory}  +++++++++++++++++++++")

    # Now make the full path to the directory
    if directory == '.':
        full_directory = abs_working_directory
    else:
        full_directory = os.path.join(abs_working_directory, directory)

    

    # Test if the full path to the full_directory exists
    if os.path.isdir(full_directory) == False:
        return f'Error: "{directory}" is not a directory'
   
  
    # Make sure the directory is inside the working_directory:
    if full_directory.startswith(abs_working_directory):
    
        if os.path.isdir(full_directory):
            try:
                ret_list = []
                for item in os.listdir(full_directory):
                    test_item = os.path.join(full_directory, item)
                    is_directory = os.path.isdir(test_item)
                    item_size = os.path.getsize(test_item)
                    value = f"- {item}: filesize={item_size}bytes, is_dir={is_directory}"
                    ret_list.append(value)
                return ('\n').join(ret_list)
            except Exception:
                print(f"Error: {Exception}")
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    else:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    


def main():
   
    
    directory = '.'
    result = get_files_info(directory)
    print(f"{result}")

if __name__ == '__main__':
    main()

