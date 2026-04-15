# Voxtral TTS

> 🗣️ High-Quality AI Text-to-Speech & Zero-Shot Voice Cloning Powered by Mistral AI

[![Website](https://img.shields.io/badge/Website-Visit-blue)](https://voxtral-tts.com)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Mistral AI](https://img.shields.io/badge/Powered%20by-Mistral%20AI-orange)](https://voxtral-tts.com)

![Voxtral TTS Screenshot](screenshot.png)

[**Voxtral TTS**](https://voxtral-tts.com) is a cutting-edge AI text-to-speech solution powered by Mistral AI's open-source 4B parameter model. It delivers studio-quality speech synthesis with revolutionary zero-shot voice cloning capabilities — requiring just 2-3 seconds of reference audio to replicate any voice with stunning accuracy. Supporting 9 languages including English, French, German, Spanish, Dutch, Portuguese, Italian, Hindi, and Arabic, Voxtral TTS achieves an impressive 70ms model latency, making it ideal for real-time voice agents, conversational AI, and live dubbing pipelines. With cross-lingual voice cloning and code-mixing support, you can clone a voice in one language and speak in another seamlessly.

## ✨ Features

- **Zero-Shot Voice Cloning** - Clone any voice from just 2-3 seconds of audio with no fine-tuning required
- **Ultra-Low Latency** - 70ms model latency with ~9.7x real-time factor for instant speech generation
- **9 Languages Supported** - English, French, German, Spanish, Dutch, Portuguese, Italian, Hindi, and Arabic
- **Cross-Lingual Cloning** - Clone a voice in one language and generate speech in another
- **Open Source** - Fully transparent CC BY NC 4.0 licensed model available on Hugging Face
- **No Emotion Tags** - Natural prosody without complicated markup or manual annotation
- **Self-Hostable** - Deploy on your own infrastructure with full control

## 🚀 Quick Start

```python
import requests

# Using Voxtral TTS API
api_url = "https://voxtral-tts.com/api/synthesize"

payload = {
    "text": "Hello! Welcome to Voxtral TTS, the most natural AI voice synthesis.",
    "voice": "default",
    "language": "en"
}

response = requests.post(api_url, json=payload)

# Save the generated audio
with open("output.mp3", "wb") as f:
    f.write(response.content)

print("Audio generated successfully!")
```

## 🎯 Use Cases

- **Podcast Production** - Generate natural-sounding podcast intros and outros
- **Customer Support** - Create warm, professional IVR and chatbot voice-overs
- **Content Creation** - Voice-over for YouTube videos, courses, and presentations
- **Accessibility** - Convert text content to speech for visually impaired users
- **Voice Agents** - Build real-time conversational AI with natural voices
- **Video Dubbing** - Translate and dub content into multiple languages

## 📚 Resources

- [Official Website](https://voxtral-tts.com)
- [What is Voxtral TTS](https://voxtral-tts.com/what-is-voxtral-tts)
- [Voxtral TTS Review & Benchmarks](https://voxtral-tts.com/voxtral-tts-review)
- [Try Voxtral TTS Online](https://voxtral-tts.com/voxtral-text-to-speech)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

Made with ❤️ by the [Voxtral TTS](https://voxtral-tts.com) team
