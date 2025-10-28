import os
import subprocess
from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file", 
    description="Lists content of files in the specified directory (limited to 10000 chars), constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory and file to run from, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="The arguments to pass to the function.",
            ),
          },
        ),
    )


MAX_CHARS = 10000

def run_python_file(working_directory, file_path, my_args = None):
    ''' The "working_directory" is the directory we want to work in WITHOUT its
        absolute path. --> hard-wired here
        The "filepath" is the subdirectory and file to this working_directory.
        '''
    # Absolute path to the working_directory
    #working_directory = "/home/jbplc/workspace/my_ai_proj"
    abs_working_directory = os.path.abspath(working_directory)
    full_path = os.path.join(abs_working_directory, file_path)
   
  #  print(f"cwd = {os.getcwd()}")

    abs_file_path = os.path.abspath(full_path)

    

    # print(f"full_path = {full_path}")
    # print(f"type : {type(full_path)}")
    # print(f"exists?   {os.path.exists(full_path)}")

    # print(f"abs_working_directory = {abs_working_directory}")
    # print(f"full_path = {full_path}")
    # print(f"abs_file_path = {abs_file_path} !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    # print(f"abs_file_path exists : {os.path.exists(abs_file_path)}")

    # Test if the full path to the file exists
    if os.path.isfile(full_path) == False: # or os.path.isfile(abs_file_path) == False:
       return f'Error: File "{file_path}" not found.'
    
    # Test if the ending is '.py'
    if full_path.endswith('.py') == False:
        return f'Error: "{file_path}" is not a Python file.'
   

  
    # Make sure the directory is inside the working_directory:
    testdirname = os.path.dirname(full_path)
    if abs_file_path.startswith(abs_working_directory):
    
       
        commands = ["python", full_path]
        if my_args:
            commands.extend(my_args)
        try:
            completed_process = subprocess.run(commands,
                                               check = True,
                                               timeout = 30,
                                               capture_output=True,
                                               text = True,
                                               cwd = abs_working_directory )
                
            output = []
            if completed_process.stdout:
                output.append(f"STDOUT:\n{completed_process.stdout}")
            if completed_process.stderr:
                output.append(f"STDERR:\n{completed_process.stderr}")
            if completed_process.returncode != 0:
                output.append(f"Process exited with code {completed_process.returncode}")
            
            
            if completed_process.returncode != 0:
                ret_str += f"Process exited with code {completed_process.returncode}"
            
            return ('\n').join(output) if output else "No output produced."
        except Exception as e:
            return f"Error: executing Python file: {e}"

       
    else:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'


if __name__ == "__main__":
    completed_process = subprocess.run(["ls"],
                                        check = True,
                                        timeout = 30,
                                        stdout = subprocess.PIPE,
                                        stderr = subprocess.PIPE,
                                        text = True )
    print(f"stdout = {completed_process.stdout}")
    print(f"return code = {completed_process.returncode}")
    result = run_python_file("workspace/my_ai_proj/calculator", "new_print.py", [])
    print(f"{result}")