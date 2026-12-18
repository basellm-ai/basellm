#!/bin/sh
# BaseLLM (Base Interactive AI gateway): first request with curl
# BASELLM_URL: your installation, e.g. http://localhost:3000
# BASELLM_KEY: project API key from Projects & Departments (sk-ffm-...)
curl -s "$BASELLM_URL/api/v1/chat/completions" \
  -H "Authorization: Bearer $BASELLM_KEY" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"Hello"}]}'
