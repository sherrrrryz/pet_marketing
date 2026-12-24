---
title: ElevenLabs Skills and MCP server (ElevenLabs)
domain: skills
type: social-and-video
angle: elevenlabs--skills-and-mcp
skill_name: text-to-speech, speech-to-text, sound-effects, music, dubbing, voice-isolator and others
publisher: ElevenLabs
source_url: https://github.com/elevenlabs/skills
kind: skill-pack
runs_on: [claude-code, codex, cursor, any-agent-skills-client, any-mcp-client]
requires: [ElevenLabs account, ELEVENLABS_API_KEY for the skills, or OAuth for the hosted MCP server]
licence: MIT
cost: free tier of 10k credits a month per the vendor's MCP README; paid plans beyond
maintenance: "elevenlabs/skills 658 stars, last push 2026-12-22; elevenlabs/elevenlabs-mcp 1.6k stars, last push 2026-08-20, marked deprecated in favour of the hosted server"
verification: read-readme
jobs: [fill-the-book]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, heygen--hyperframes.md, heygen--heygen-skills.md, coreyhaines31--video.md, ../../04-ai/risks-and-compliance/ai-disclosure-laws-by-state.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ElevenLabs Skills and MCP server

## What it is

Two official ElevenLabs offerings for agents. The skill pack `elevenlabs/skills` (installed with `npx skills add elevenlabs/skills`) lists thirteen skills in its README: text-to-speech, speech-to-text, speech-engine, realtime, migration, agents, sound-effects, music, voice-changer, voice-isolator, dubbing, onboarding and setup-api-key, with trigger and functional evaluations in the repo. The older local MCP server `elevenlabs/elevenlabs-mcp` carries a deprecation notice in its README pointing to a hosted MCP server at `https://api.elevenlabs.io/v1/mcp` with OAuth. Only the two READMEs were read; individual skill files were not opened.

The voice-agent skills (agents, speech-engine, realtime) belong to the lead-handling category. This file covers the audio-for-video use.

## What it does

For social video: generates voiceover from text, transcribes speech with timestamps (the basis for captions), removes background noise from a recording, generates sound effects and music from a description, changes one voice to another, and dubs audio or video into other languages while keeping the original speaker's voice.

## Trigger conditions

Per the README table, each skill is used for its named task: converting text to speech, transcribing audio, isolating vocals, generating a music track, dubbing a video. Trigger wording inside each skill was not read.

## Inputs and outputs

Inputs: text, or an audio or video file. Outputs: audio files, transcripts with timestamps, dubbed media. Most skills include Python, JavaScript and command-line examples according to the README.

## Tools and connectors required

An API key in `ELEVENLABS_API_KEY` for the skills; the `onboarding` skill puts one in the project's environment file. The hosted MCP server uses OAuth so no key is copied into the client. The README warns against an outdated JavaScript package name.

## Method it encodes

The READMEs describe capability, not method. The pack is developer documentation in skill form: how to call each product correctly, with a maintenance skill that updates the others from the vendor's changelog.

## Quality and depth

Well maintained with evaluations for every skill, which is uncommon. Scope is tightly technical. Nothing in it addresses marketing use.

## Maintenance, licence and cost

MIT. The skill pack was pushed two days before observation; the local MCP repository says it is no longer actively maintained. The MCP README mentions a free tier with 10k credits a month; current plan prices were not read.

## Fit for a grooming business

Two narrow, real uses. The voice isolator addresses the most common defect in grooming video: dryers, clippers and barking drowning out the groomer's voice. Running a clip's audio through isolation before posting makes talk-to-camera content usable from a working salon. Transcription with timestamps gives accurate captions, which matter because much social video is watched muted. Generated voiceover is a weaker fit: a synthetic voice over a local salon's video loses the personal trust that the owner's own voice carries, and cloned or synthetic voices may need labelling. Dubbing is useful where a second language is common among local clients. All of this needs an agent that can run code or an MCP client; from a phone, an editing app's built-in noise removal and auto-captions is the practical substitute.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Have someone else film a 20-second tip while you keep your hands and eyes on the dog, with the owner's written permission to post it; isolate the voice so the dryer does not bury it.
2. Transcribe it and burn in two-line captions.
3. Use one generated music bed for all Reels so the brand sounds consistent; check ElevenLabs' commercial-use terms for your plan first (not read for this file).
4. Dub the top three videos into the second language of your area and post them as separate Reels.
5. Keep your own voice for anything personal; label synthetic audio where platforms ask.

Example prompt: "Using the ElevenLabs tools: take today.mp4, isolate my voice from the dryer noise, give me a timestamped transcript for captions, and generate a calm 20-second acoustic music bed I can reuse. Do not replace my voice."
