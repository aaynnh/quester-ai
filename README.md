# Quester.ai — the local friend for Delhi

**[Live demo ↗](https://aaynnh.github.io/quester-ai/)**

An AI local guide that helps people experience Old and North Delhi like a local. Tell it your time, budget and mood ("4 hours free, ₹2,000 to spend, show me what locals actually do") and it plans real places, each with a reason to go, a local tip, a source and a price estimate.

Built by team **Sidequestrs** for the Applied AI Challenge at Masters' Union: Aaynn Kaul (CTO & COO), Yuval Bablani (CEO & CMO), Madhurendra Tiwari (CAiO & CDO).

## What it does

- **Understands messy requests**: extracts area, vibe, budget, time, group size and persona from free text, Hinglish and typos included. An LLM returns JSON; a regex parser takes over if the model is unavailable.
- **Recommends places**: top 3 cards with "why go", local tip, source, price and hours. At most one famous place per answer; lesser-known places are labelled. A "why these?" panel shows the filters and score bars.
- **Plans outings**: a trip builder that fits stops into your time and budget, checks each place is open on arrival, and adds walking, e-rickshaw and Yellow Line metro legs with fare estimates.
- **Handles edge cases**: one clarifying question for vague asks (max 2, then defaults), widens the search once when nothing matches, a repeat detector, a frustration path, "Talk to the team" escalation, and a distress path that stops recommendations and points to 112.
- **Learns from users**: Worth it / Skip / Was closed check-ins on every card.

## How it ranks

```
score = 0.5 × taste match + 0.3 × tip strength + 0.2 × (1 − fame)
```

Hard filters run first: open at the given time (IST, including past-midnight closing), closed days, seasonal items, a 21+ gate, and budget. Rule: no source, no suggestion.

## Pilot

Five neighbourhoods on Delhi Metro's Yellow Line: Chandni Chowk / Old Delhi, Civil Lines, DU North Campus, Kamla Nagar and Hudson Lane. 31 seeded places, each with a local tip. All are marked unverified until checked in person.

## Run it

`index.html` is self-contained. Open it in a browser: without an LLM connection it uses the built-in rule-based parser, so the full flow still works. The live version runs as a Claude artifact, where it also uses Claude for understanding and the 2-line intro, plus voice input, read-aloud and saved check-ins.

## Repo layout

```
index.html                     the chatbot (UI, parser, ranking, trip planner, place data)
docs/conversation-flow.svg     conversation flow diagram
docs/flow_diagram.py           script that generates the diagram
docs/quester_places_template.csv  template for adding verified places
docs/*.pdf                     Submissions 2 (platform selection) and 3 (conversation flow)
```

## Roadmap

Verify places on foot, move place data to Supabase (Postgres + PostGIS), a quality gate (2+ tips or verified within 60 days), auto-hiding places after two "closed" reports, events ("what's happening nearby"), and a Voiceflow chat front end with voice for about 30% of use.
