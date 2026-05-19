# AI Digital Twin

A chat interface where visitors can interact with an AI representation of Samuel Lau. The AI responds based on personality and background data — LinkedIn profile, personal facts, writing style, and a biographical summary.

## Architecture

```
frontend/   Next.js chat UI (static export → S3 + CloudFront)
backend/    FastAPI app running on AWS Lambda
terraform/  Infrastructure as code
scripts/    Deploy and destroy helpers
```

**Data flow:** User message → `POST /chat` → session memory + personality prompt → OpenAI (`gpt-4o-mini`) → response saved to S3 memory → returned to frontend.

## Local development

### Prerequisites

- Node.js
- Python 3.12+
- [uv](https://github.com/astral-sh/uv)
- An OpenAI API key

### Backend

```bash
cd backend
uv venv && source .venv/bin/activate
uv sync
echo "OPENAI_API_KEY=sk-..." > .env
uvicorn app.main:app --reload
# Runs at http://localhost:8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
# Runs at http://localhost:3000
```

## Personalisation

Edit the files in `backend/data/` to customise the AI's personality:

| File | Purpose |
|---|---|
| `facts.json` | Structured facts (skills, experience, interests) |
| `linkedin.pdf` | LinkedIn profile |
| `style.txt` | Writing style and tone guidelines |
| `summary.txt` | Short biographical summary |

## Deployment

### Prerequisites

- AWS CLI configured (`aws configure`)
- Terraform >= 1.0
- A `terraform/dev_secrets.tfvars` file:

```hcl
openai_api_key = "sk-..."
```

### Deploy

```bash
./scripts/deploy.sh dev     # or test / prod
```

This will:
1. Package the backend into a Lambda zip
2. Provision infrastructure via Terraform (S3, Lambda, API Gateway, CloudFront)
3. Build and upload the frontend to S3

### Destroy

```bash
./scripts/destroy.sh dev     # or test / prod
```

### Outputs

After deployment, the script prints:

- **CloudFront URL** — the public frontend URL
- **API Gateway URL** — the backend endpoint
