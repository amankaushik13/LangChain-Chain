from langchain_openai import OpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt= PromptTemplate(

    template='Genarate 5 interestaing facts about {topic}',
    input_variables= ['topic']
)

model =OpenAI()

parser = StrOutputParser()

chain= prompt | model | parser

result = chain.invoke ({'topic':'Cricket'})

print(result)

chain.get_graph().print_ascii()