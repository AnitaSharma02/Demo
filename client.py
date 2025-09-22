from openai import OpenAI



#client= OpenAI(
 #   api_key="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"
#)

response = client.responses.create(
    model="gpt-5",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)