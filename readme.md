# 🎙️ Assistente Virtual de Voz com IA (Google Colab)

Este projeto é um protótipo de assistente virtual desenvolvido para rodar no ambiente do Google Colab. Ele cria um fluxo completo de conversação (Ouvir -> Pensar -> Falar), integrando tecnologias de gravação via navegador, inteligência artificial e síntese de voz.

## 🚀 Funcionalidades

- **Gravação via Navegador:** Utiliza uma injeção de JavaScript para capturar o áudio do microfone diretamente no ambiente do Colab e enviá-lo para o Python.
- **Transcriçao (Speech-to-Text):** Implementa o modelo **Whisper** (OpenAI) rodando localmente na GPU do Colab para transcrever o áudio com alta precisão sem custos de API.
- **Inteligência Artificial:** Integração com a API da **OpenAI (GPT-3.5-turbo)** para processar o texto e gerar respostas inteligentes e contextuais.
- **Resposta em Áudio (Text-to-Speech):** Converte a resposta de texto da IA de volta para áudio utilizando a biblioteca **gTTS** (Google Text-to-Speech).

## 🛠️ Tecnologias Utilizadas

* **Python:** Lógica principal e orquestração do pipeline.
* **JavaScript:** Ponte entre o navegador (Client-side) e o Python (Server-side) para captura de mídia.
* **OpenAI API:** Processamento de Linguagem Natural (LLM).
* **Whisper:** Modelo de reconhecimento de fala open-source.
* **gTTS:** Síntese de voz.

## 📋 Pré-requisitos

Para executar este projeto, você precisará de:
1.  Uma conta Google (para acessar o Google Colab).
2.  Uma **API Key da OpenAI** (Você pode gerar uma [aqui](https://platform.openai.com/api-keys)).

## ⚙️ Como Executar

1.  Abra o notebook (`.ipynb`) no Google Colab.
2.  Instale as dependências necessárias executando a primeira célula (certifique-se de que `openai`, `whisper` e `gTTS` estejam instalados).
3.  Localize a linha de configuração da chave de API:
    ```python
    cliente = OpenAI(api_key="sua_api_key_aqui")
    ```
4.  Substitua `"sua_api_key_aqui"` pela sua chave real da OpenAI.
5.  Execute todas as células.
6.  Quando solicitado, fale no microfone. O assistente irá processar sua fala e responder em áudio!

## ⚠️ Nota

Este é um projeto de portfólio para fins educacionais. Lembre-se de manter sua API Key segura e não subi-la publicamente para repositórios de código.

---
*Desenvolvido por Samuel*