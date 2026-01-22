from openai import OpenAI

client = OpenAI(base_url = "https://litellm.oit.duke.edu")

prompt = "Explain MQTT"


response = client.responses.create(model = "GPT 4.1 Mini", input = prompt)

print("LLM response: ")
print(response.output_text)

