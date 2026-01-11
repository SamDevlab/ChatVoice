# Instalação das dependências (adicione isso no topo do notebook)
# !pip install openai whisper-openai gTTS

import openai
from openai import OpenAI
import whisper
from gtts import gTTS
from IPython.display import Audio, display, Javascript
from google.colab import output, userdata
from base64 import b64decode

# --- CONFIGURAÇÃO ---
# Recupera a chave de forma segura dos Segredos do Colab
try:
    my_api_key = userdata.get('OPENAI_API_KEY')
    cliente = OpenAI(api_key=my_api_key)
except:
    print("Erro: Configure sua chave API nos 'Secrets' do Colab com o nome OPENAI_API_KEY")

language = 'pt'

# --- FUNÇÕES DE GRAVAÇÃO (JavaScript Injection) ---
# Este bloco permite gravar áudio direto do navegador no ambiente Colab
RECORD = """
const sleep = time => new Promise(resolve => setTimeout(resolve, time))
const b2text = blob => new Promise(resolve => {
    const reader = new FileReader()
    reader.onloadend = e => resolve(e.srcElement.result)
    reader.readAsDataURL(blob)
})
var record = time => new Promise(async resolve => {
    stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    recorder = new MediaRecorder(stream);
    chunks = [];
    recorder.ondataavailable = e => chunks.push(e.data);
    recorder.start();
    await sleep(time);
    recorder.onstop = async e => {
        blob = new Blob(chunks, { type: 'audio/wav' });
        b64data = await b2text(blob);
        resolve(b64data);
    };
    recorder.stop();
});
"""

def record_audio(sec=5):
    print(f"Ouvindo por {sec} segundos...")
    display(Javascript(RECORD))
    js_result = output.eval_js('record(%s)' % (sec * 1000))
    audio = b64decode(js_result.split(",")[1])
    file_name = "request_audio.wav"
    with open(file_name, "wb") as f:
        f.write(audio)
    return f'/content/{file_name}'

# --- EXECUÇÃO PRINCIPAL ---

# 1. Gravar Áudio
record_file = record_audio()
display(Audio(record_file, autoplay=False)) # Autoplay false para não confundir com a resposta

# 2. Transcrever (Speech-to-Text) com Whisper Local
print("Transcrevendo áudio...")
model = whisper.load_model("small") # Carrega o modelo na RAM/GPU
result = model.transcribe(record_file, fp16=False, language=language)
transcription = result['text']
print(f"Você disse: {transcription}")

# 3. Inteligência (GPT)
print("Gerando resposta...")
response = cliente.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": transcription}]
)
chatgpt_response = response.choices[0].message.content
print(f"IA: {chatgpt_response}")

# 4. Falar (Text-to-Speech)
print("Falando...")
gtts_object = gTTS(text=chatgpt_response, lang=language, slow=False)
response_audio = "/content/response_audio.wav"
gtts_object.save(response_audio)
display(Audio(response_audio, autoplay=True))