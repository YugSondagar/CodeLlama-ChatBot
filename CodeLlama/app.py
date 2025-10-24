import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"

headers = {
    'content-type':'application/json'
}

history = []

def generate_response(prompt):
    history.append(prompt)
    final_prompt = "\n".join(history)
    data = {
        "model":"CodeMaster",
        "prompt":final_prompt,
        "stream":False
    }
    reponse = requests.post(url,headers=headers,data=json.dumps(data))

    if reponse.status_code == 200:
        reponse = reponse.text
        data = json.loads(str(reponse))
        actual_reponse = data['response']
        return actual_reponse
    else:
        print("Error: ",reponse.text)

interface = gr.Interface(
    fn=generate_response,
    inputs = gr.Textbox(lines=4,placeholder="Enter your Prompt."),
    outputs = "text"
)

interface.launch()