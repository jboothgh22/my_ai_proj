import os
from google import genai
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content", 
    description="Lists content of files in the specified directory (limited to 10000 chars), constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory and file to grab content from, relative to the working directory.",
            ),
          },
        ),
    )

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    ''' The "working_directory" is the directory we want to work in WITHOUT its
        absolute path. 
        The "filepath" is the subdirectory and file to this working_directory.
        '''
    # Absolute path to the working_directory
   # working_directory = "/home/jbplc/workspace/my_ai_proj"
    abs_working_directory = os.path.abspath(working_directory)

    full_path = os.path.join(abs_working_directory, file_path)

    # Test if the full path to the file exists
    if os.path.isfile(full_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
   
  
    # Make sure the directory is inside the working_directory:
    if full_path.startswith(abs_working_directory):
        try:
            with open(full_path, 'r') as f:
                file_content_string = f.read(MAX_CHARS)

            if len(file_content_string) == MAX_CHARS:
                file_content_string = file_content_string + f"[...File {file_path} truncated at 10000 characters]."
            
            return file_content_string
        except Exception:
            print(f"Error: {Exception}")
    else:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'