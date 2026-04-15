#!/usr/bin/env python3
"""
Voxtral TTS Quick Start Example
================================

This example demonstrates how to use Voxtral TTS for text-to-speech synthesis.

Visit https://voxtral-tts.com for more information and documentation.
"""

import requests
import os

# Voxtral TTS API endpoint
API_URL = "https://voxtral-tts.com/api/synthesize"


def text_to_speech(text: str, voice: str = "default", language: str = "en") -> bytes:
    """
    Convert text to speech using Voxtral TTS.
    
    Args:
        text: The text to convert to speech (up to 5000 characters)
        voice: Voice profile to use (default, or custom cloned voice ID)
        language: Language code (en, fr, de, es, nl, pt, it, hi, ar)
    
    Returns:
        Audio data as bytes (MP3 format)
    """
    payload = {
        "text": text,
        "voice": voice,
        "language": language
    }
    
    response = requests.post(API_URL, json=payload)
    response.raise_for_status()
    
    return response.content


def main():
    # Example: Basic text-to-speech
    print("Generating speech from text...")
    
    text = "Welcome to Voxtral TTS! This is an example of high-quality AI text-to-speech synthesis powered by Mistral AI."
    
    audio = text_to_speech(text)
    
    with open("output.mp3", "wb") as f:
        f.write(audio)
    
    print("Audio saved to output.mp3")
    print("Visit https://voxtral-tts.com to try more features.")


if __name__ == "__main__":
    main()
