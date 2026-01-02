# To create a session with query url
curl \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1/projects/project-adk-agent/locations/us-central1/reasoningEngines/5881978190276067328:query \
  -d '{"class_method": "async_create_session", "input": {"user_id": "u_123"},}'

# https://us-central1-aiplatform.googleapis.com/v1/projects/vertex-ai-rag-demo-467217/locations/us-central1/reasoningEngines/6634481749302706176:queryh

# get session id


# Query
curl \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  https://us-central1-aiplatform.googleapis.com/v1/projects/project-adk-agent/locations/us-central1/reasoningEngines/5881978190276067328:streamQuery?alt=sse \
  -d '{
    "class_method": "async_stream_query",
    "input": {
      "user_id": "u_123",
      "session_id": "4857885913439920384",
      "message": "Hey whats the weather in new york today?"
    }
  }'

#   https://us-central1-aiplatform.googleapis.com/v1/projects/vertex-ai-rag-demo-467217/locations/us-central1/reasoningEngines/6634481749302706176:streamQuery?alt=sse


#Query::
# (venv) PS C:\Users\satheesh kumar\OneDrive\Desktop\ADK> curl.exe -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json" -d '{\"class_method\":\"async_create_session\",\"input\":{\"user_id\":\"u_123\"}}' https://us-central1-aiplatform.googleapis.com/v1/projects/vertex-ai-rag-demo-467217/locations/us-central1/reasoningEngines/6634481749302706176:query                                    
# {
#   "output": {                                                                                                                                  
#     "lastUpdateTime": 1767102522.4958689,
#     "appName": "6634481749302706176",
#     "id": "1468571226854129664",
#     "userId": "u_123",
#     "events": [],
#     "state": {}
#   }
# }

# vishnu151200 acc:

# https://us-central1-aiplatform.googleapis.com/v1/projects/project-adk-agent/locations/us-central1/reasoningEngines/5881978190276067328:query