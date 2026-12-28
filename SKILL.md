
---
name: tds-video-search
description: Find relevant TDS course video discussions and return timestamped YouTube links for student questions.
---

# TDS Video Search Skill

## Purpose

Find relevant discussions in TDS course videos for questions about the Tools in Data Science course.

Use the TDS Video Search API to locate relevant transcript segments and their timestamps.

## Search API

Base URL:

https://tds-search-api.onrender.com

Search endpoint:

GET /search?q=YOUR_QUESTION&limit=20

The API returns:
- Video title
- Video ID
- Transcript timestamp
- Transcript text
- Relevance score
- Direct YouTube URL

## Instructions

When a student asks a question:

1. Understand the main topic and identify important keywords.
2. Search the API using the student's question.
3. If necessary, perform additional searches using shorter or alternative keyword combinations.
4. Examine the returned transcript text to identify discussions that genuinely address the question.
5. Prefer results that directly answer the question rather than merely containing similar words.
6. Select up to five distinct YouTube links.
7. Rank links from the most relevant discussion to the least relevant.
8. Preserve the exact timestamps supplied by the API.
9. Do not invent video IDs, timestamps, or discussions.
10. Do not include irrelevant links just to reach five results.

## YouTube Links

Use the URL returned by the API.

The expected format is:

https://www.youtube.com/watch?v=VIDEO_ID&t=SECONDSs

## Final Response Format

Return ONLY valid JSON.

Use this exact structure:

{
  "question": "Original student question",
  "links": [
    "https://www.youtube.com/watch?v=VIDEO_ID&t=SECONDSs"
  ]
}

Requirements:

- The question field must contain the original question.
- The links field must be an array of strings.
- Include at most five distinct links.
- Put the most relevant link first.
- Return an empty array if no relevant discussion is found.
- Do not include explanations, Markdown fences, or additional fields.
- Ensure the response is valid JSON.
