# Serverless URL Shortener on AWS

![Architecture](./architecture.png)

## Overview
A fully serverless URL shortener built using AWS services:
- **Frontend:** Static `index.html` hosted on S3
- **API Gateway (REST):** Handles `/shorten` and `/{code}` routes
- **Lambda (Python 3.9):**
  - `shorten_url`: Generates a short code and stores mapping in DynamoDB
  - `redirect_url`: Looks up short code and issues HTTP 301 redirect
- **DynamoDB:** Table `ShortUrls` storing `{ shortCode, longUrl }`
- **IAM:** Grants Lambdas access to DynamoDB

## Folder Structure
```
serverless-url-shortener/
│
├── backend/
│   ├── shorten_url.py
│   └── redirect_url.py
│
├── frontend/
│   └── index.html
│
├── architecture.png
└── README.md
```

## Usage
1. Open the frontend in your browser (`index.html` from S3 hosting).
2. Enter a long URL in the input field.
3. Click **Shorten URL**.
4. Copy the generated short link and open it in the browser to be redirected.

## License
MIT
