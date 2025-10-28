import os
from google import genai
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file", 
    description="Lists content of files in the specified directory (limited to 10000 chars), constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory and file to write content from, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The information to write into the file.",
            ),
          },
        ),
    )

MAX_CHARS = 10000

def write_file(working_directory, file_path, content):
    ''' The "working_directory" is the directory we want to work in WITHOUT its
        absolute path. 
        The "filepath" is the subdirectory and file to this working_directory.
        The content is what is to be written.
        '''
    # Absolute path to the working_directory
    #working_directory = "/home/jbplc/workspace/my_ai_proj"
    abs_working_directory = os.path.abspath(working_directory)

    full_path = os.path.join(abs_working_directory, file_path)


    # Test if the full path to the file exists
   # if os.path.isfile(full_path) == False:
        # Create the file:

    #    return f'Error: File not found or is not a regular file: "{file_path}"'
   
  
    # Make sure the directory is inside the working_directory:
    testdirname = os.path.dirname(full_path)
    if testdirname.startswith(abs_working_directory):
        try:
            if os.path.exists(testdirname) == False:
                os.mkdirs(testdirname)
                
            with open(full_path, 'w') as f:
                f.write(content)

            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        except Exception:
            print(f"Error: {Exception}")

    else:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
