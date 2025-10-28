from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

my_tests = [("calculator", "main.py", []),
            ("calculator", "main.py", ["3 + 5"]) ,
            ("calculator", "tests.py", []),
            ("calculator", "../main.py", []),
            ("calculator", "nonexistent.py", []),
            ("calculator", "lorem.txt", [])
]

#    "calculator", "lorem.txt", "wait, this isn't lorem ipsum"), 
#            ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
 #           ("calculator", "/tmp/temp.txt", "this should not be allowed")
#]
         

for test_working_directory, filename, my_arg in my_tests:
   # test_working_directory, test_directory = item
   # print(f"test w d = {test_working_directory}   test d = {test_}")
    result = run_python_file(working_directory=test_working_directory, 
                            file_path = filename, my_args = my_arg)
    
    print(f"Result for {filename} file:")
    print(f"{result} \n")