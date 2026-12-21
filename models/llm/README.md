# Chat models (llama.cpp router :8080)

Nothing here is required. Weights are git-ignored; this folder is simply the
drop-in spot for chat GGUFs:

- put any `.gguf` with a chat template anywhere under `models/llm/` (subfolders
  are fine), then run `gs models --refresh` — the router and `pi` (`3gr/...`)
  pick it up;
- or keep models in your own folder and add it to `local.env.cmd`:

      set "GS_LLM_MODELS_DIR=D:\AI\chat"

  (or share one root for all local tools with `setx LOCAL_LLM_MODELS D:\AI\Models`).

`gs models --refresh` scans the models root plus every chat root recursively;
`models.manifest.json` (group `llm`) is only the tested default (Qwen3.5-2B
Q8_0, ~2 GB) for a fresh clone and is optional if you bring your own model.
`gs models fetch` skips a model that is already present in any chat root.
