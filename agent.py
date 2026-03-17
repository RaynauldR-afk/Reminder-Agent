from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
llm =ChatOpenAI()

llm = ChatOpenAI(model="gpt-4o-mini")

prompt= ChatPromptTemplate.from_template(
    "Extract task and time from: {input}. Return in format: task | time"

)

def parse_reminder(user_input):
    chain=prompt | llm
    response = chain.invoke({"input": user_input})

    try:
        task, time= response.content.split("|")
        return task.strip(), time.stript()
    except:
        return None, None