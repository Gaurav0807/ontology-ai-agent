from rdflib import Graph
import boto3
from langchain_aws import ChatBedrock

g = Graph()
g.parse("company.ttl", format="turtle")

ontology = g.serialize(format="turtle")

llm = ChatBedrock(
    client=boto3.client(
        "bedrock-runtime",
        region_name="us-east-1"
    ),
    model_id="anthropic.claude-3-haiku-20240307-v1:0"
)

#question = "Who is Amit's skip manager?"

# question = "How are you ?"

while True:
    question = input("Enter the question :- \n")
    if question == "quit":
        break
    else:
        prompt = f"""
        You are an ontology assistant.

        Use only the ontology below.

        {ontology}

        Question:
        {question}
        """

        response = llm.invoke(prompt)

        print(response.content)