# AI Voice and WhatsApp Booking Agent

Case study of AI booking systems built for appointment based businesses.

Live case studies:
- https://mubashirqaddos.vercel.app/work/ai-voice-booking-agent/
- https://mubashirqaddos.vercel.app/work/whatsapp-restaurant-assistant/

## Problem

Missed calls and slow WhatsApp replies lose bookings. Staff also spend time answering the same questions about services, prices, timings and availability.

## System

- Voice agent answers calls and collects booking details
- WhatsApp assistant answers menu, service and timing questions
- Qualification checks service, location, date and contact details
- Calendar availability is checked before confirming
- Reminders reduce no shows
- Human handoff happens for complaints, special requests and uncertain answers
- Every conversation is logged for review

## Architecture

```text
Call or WhatsApp message
  -> AI agent conversation
  -> qualification and intent detection
  -> calendar or business system check
  -> booking confirmation and reminder
  -> CRM log and human handoff when needed
```

## Stack

Vapi, Make, Twilio, WhatsApp API, OpenAI API, Google Calendar, webhooks and CRM automation.

## This repository

Client prompts, phone numbers, credentials and conversation data are not included. `demo/` contains synthetic booking qualification logic with tests.

## Run the demo

```bash
python -m unittest discover -s demo -p "test_*.py"
```

## Built by

Mubashir Qaddos, AI Automation Engineer and AI Agents Developer.
Portfolio: https://mubashirqaddos.vercel.app
