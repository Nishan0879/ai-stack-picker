# Layer 4: Ship and scale

## FastAPI: put the AI behind an API
FastAPI is one of the most popular ways to turn Python into a web API. It uses Pydantic for request and response shapes, so it fits Pydantic AI naturally. Checked with 0.168.

Pick it for any Python AI app that a website, phone app or other service will call. The starter's `app/main.py` is about 20 lines: `/health` and `POST /ask`.

Run locally with `uvicorn app.main:app --reload`. Docs appear at `/docs` automatically.

Before going public:
- Add auth (an API key header at minimum).
- Add rate limits, because every request costs model money.
- Set a timeout on agent runs.
- Never return raw errors that contain prompts or keys.

Hosting: Render, Railway, Fly.io or a small VPS cost a few dollars a month. You don't need GPUs to call hosted models like Claude or GPT.

## Modal: GPUs without managing servers
Modal runs Python on cloud GPUs and charges only while the code runs. It raised $750M at a $15.75B valuation in Oct 2026.

Pick it when the app needs a GPU: running an open model, fine-tuning, batch jobs over many files, or embeddings at scale. It also works for the API itself if you want one platform.

Skip it when you only call hosted model APIs. A normal host is simpler and cheaper.

The pattern: decorate a function with `@app.function(gpu="...")` and deploy with `modal deploy`. Check modal.com/docs for current GPU names and prices.

## Unsloth: fine-tune open models on one GPU
Fine-tuning trains an open model on your own examples, so it writes in your style or format. Unsloth's own benchmarks show about 2x faster training with up to 70% less GPU memory (it varies by model). It has free notebooks to start.

Pick it only when all of these are true:
- Prompting and search have been tried and still fall short.
- There are 500+ good examples.
- There's a clear reason: a fixed style or format, a lower cost per call, or privacy (running the model yourself).

Most apps never need this. Say so.

## Ray: from one machine to many
Ray spreads Python work across many machines for data processing, training and serving. It had 237M downloads by Oct 2025, when it joined the PyTorch Foundation (with PyTorch and vLLM).

Pick it when one machine is too slow: big batch jobs, distributed training, or serving across many GPUs. For a beginner app it's almost always "skip for now". Name the signal instead: "When a job takes hours on one machine, look at Ray."
