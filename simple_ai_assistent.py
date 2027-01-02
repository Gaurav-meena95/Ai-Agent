import json 
from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import TOOLS, FUNCTION_NAMET_TO_FUNCTION

load_dotenv() #by default look for .env file

client = OpenAI(
    base_url= os.getenv('BASE_URL'),
    api_key=os.getenv('API_KEY')
)
messages = []
# messages.append(
#     {
#     'role':'system',
#     'content':'give response in 20 words'
#     }
# )
while True:
    user_input = input('\n GM:')
    if user_input.lower() in ['exit','close','bye']:
        break
    messages.append({
        'role':'user',
        'content':user_input
    })
    # 1st call to LLM API
    response = client.chat.completions.create(
        model=os.getenv('MODEL'),
        messages=messages,
        tools=TOOLS
    )
    msg = response.choices[0].message
    
    if msg.tool_calls:
        messages.append(msg)
        for tool_call in msg.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments or '{}')
            fn = FUNCTION_NAMET_TO_FUNCTION[function_name]
            result = fn(**function_args)
            messages.append({
                'role':'tool',
                'tool_id':tool_call.id,
                'content':str(result)
            })
        #2nd call to LLM API
        response = client.chat.completions.create(
            model=os.getenv('MODEL'),
            messages=messages
        )
        msg = response.choices[0].message
    messages.append({
        'role':'assistant',
        'content':msg.content 
    })
                

    print('Assistant:' + msg.content)
