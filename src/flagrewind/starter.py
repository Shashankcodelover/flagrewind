"""Starter files written by `flagrewind init`."""

from __future__ import annotations

STARTER_CONFIG = """\
version: 1

flagsmith:
  # Names of environment variables, not the values. Set them in .env or your shell.
  api_url_env: FLAGSMITH_API_URL
  admin_key_env: FLAGREWIND_ADMIN_KEY
  # Must match your Flagsmith project name exactly.
  project: My Project

environments:
  # FlagRewind never writes to an environment unless writable is true.
  production:
    writable: false

journal:
  webhook_port: 8787
  webhook_secret_env: FLAGREWIND_WEBHOOK_SECRET
  audit_poll_seconds: 15

symptoms:
  # Service that reports error rates. If it is unreachable, describe the incident
  # yourself with: flagrewind investigate --symptom "checkout errors"
  source: demo
  demo_url: http://localhost:8001
  error_rate_threshold: 0.05
  baseline_window_s: 120
  detect_window_s: 30

code:
  # Folders searched for flag names, relative to this file.
  paths:
    - src

llm:
  # Optional. Use --no-llm to skip the model completely.
  base_url_env: LLM_BASE_URL
  api_key_env: LLM_API_KEY
  model_env: LLM_MODEL
  temperature: 0
  max_calls_per_incident: 3
  timeout_s: 30

policy:
  allowed_actions:
    - revert_change
    - disable_for_segment
  confidence_floor: 0.6
  verify_seconds: 60
  sdk_refresh_seconds: 5
"""
