import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from my_config import *
from my_functions import *


def call_function(function_call_part, verbose = ""):
    """ 
    The function_call_part is a types.FunctionCall and has
    a .name and a .args property. 
    verbose == True prints more information, False is quiet.
    """
    print(f"call_function verbose = {verbose}")
    if verbose == '--verbose':
         print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
         print(f"Calling function: {function_call_part.name}")

    # Now prepare to call the function by adding in a working directory 
    # to the args dictionary

    function_call_part.args["working_directory"] = "./calculator"
    
    # select the function to run
    match function_call_part.name:
         case "get_file_content":
              function_result = get_file_content(**function_call_part.args)
         case "get_files_info":
              function_result = get_files_info(**function_call_part.args)
         case "write_file":
              function_result = write_file(**function_call_part.args)
         case "run_python_file":
              function_result = run_python_file(**function_call_part.args)
         case _:
              # No function found default behaviour.
              return types.Content(
                            role="tool",
                            parts=[
                                    types.Part.from_function_response(
                                    name=function_call_part.name,
                                    response={"error": f"Unknown function: {function_call_part.name}"},
                                    )
                                ],
                            )

    return types.Content(
    role="tool",
    parts=[
        types.Part.from_function_response(
            name=function_call_part.name,
            response={"result": function_result},
        )
      ],
    )
              
def generate_content(client, messages, verbose):
       
        response = client.models.generate_content(
            model = "gemini-2.0-flash-001", 
            contents = messages,
            config=types.GenerateContentConfig(tools = [available_functions],
                                            system_instruction=system_prompt
                                            )
            )

        if verbose == '--verbose':
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        
        if response.candidates: 
            i_candidate = 0
            for candidate in response.candidates:
                
                the_response = candidate.content #candidate.content.parts[0].text
                i_candidate += 1
               
                
                messages.append(the_response)

        # Check for a function call
        if not response.function_calls:
            return response.text

        function_responses = []
        for function_call_part in response.function_calls:
            function_call_result = call_function(function_call_part, verbose = "--verbose")

            if (not function_call_result.parts or not function_call_result.parts[0].function_response):
                 raise Exception("empty function call result")
            
            if verbose == '--verbose':
                print(f"-> {function_call_result.parts[0].function_response.response}")
            function_responses.append(function_call_result.parts[0])

        if not function_responses:
            raise Exception("no function responses generated, exiting.")

        messages.append(types.Content(role="user", parts=function_responses))

        if response.candidates[0].content.parts[0].function_call:
            function_call_part = response.candidates[0].content.parts[0].function_call
            print(f"Function to call: {function_call_part.name}")
            print(f"Arguments: {function_call_part.args}")
            
            function_call_result = call_function(function_call_part, verbose = "--verbose")
            
            if function_call_result.parts[0].function_response.response is None:
                raise f"Fatal Error: No result from function call"
            elif verbose == '--verbose':
                print(f"-> {function_call_result.parts[0].function_response.response}")
            
        
        #  In a real app, you would call your function here:
        #  result = schedule_meeting(**function_call.args)
        else:
            print("No function call found in the response.")
            print(response.text)   
    
        
    
    

def main():
    #print("Hello from my-ai-proj!")
    #print(f"current directory = {os.getcwd()}")

    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    verbosity = '--verbose' in sys.argv
    if verbosity:
        verbose_flag = "--verbose"
    else:
        verbose_flag = "not verbose"

    print(f"verbose_flag = {verbose_flag}")
    
    if len(sys.argv) > 1:
        user_prompt = sys.argv[1]
            
        messages = [
        types.Content(role="user", parts=[types.Part(text = user_prompt)])
    ]

    else:
        print(f"Error: You must provide a question for the AI.")
        exit(1)

    
    iter_count = 0
    while True:
        iter_count += 1

        if iter_count >= MAXITERS:
            print(f"Maximum iterations {MAXITERS} reached.")
            sys.exit(1)

        try:
            final_response = generate_content(client, messages, verbose_flag)
            if final_response:
                print(f"Final Response:")
                print(f"{final_response}")
                break
        except Exception as e:
            print(print(f"Error in generate_content: {e}"))



    
 
    

if __name__ == "__main__":
    main()
