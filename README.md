# AI Role Assignment Matrix

AI Role Assignment Matrix is a local prompt-generation tool based on the hypothesis that different AI models may be better suited for different business roles because they tend to pass through different semantic paths.

It does not connect to external AI APIs.
It does not send user input to any LLM or external service.
It only generates local, copy-and-paste prompt text.

These tools are small local-first experiments for designing AI workflows through semantic roles, not benchmarks or claims about model internals.

これらのツールは、AIモデルの内部構造を断定するものではなく、意味的な役割分担によってAIワークフローを設計するためのローカル実験です。

日本語：

AI Role Assignment Matrix は、AIモデルごとの意味アトラクターに基づいて、業務ごとのAI配属を提案するローカルプロンプト生成ツールです。

外部AI APIには接続しません。
入力内容をLLMや外部サービスへ送信しません。
ローカルでコピー用プロンプトを生成するだけです。

## Concept

The goal is not to ask which AI is the smartest.

The goal is to ask:

- What kind of semantic processing does this task need?
- Which AI model may be suited for that processing?
- Which NeuroState settings may help guide the output?
- What should a human review before using the result?

In short:

Use AI models like staff assigned to suitable departments, not like one universal employee.

AIを万能社員として使うのではなく、得意部署に配属する。

## Phase 1 Features

- Local Gradio UI
- No external AI API connection
- Business category selector
- Task description input
- Output format selector
- Important-factor checkboxes
- Risk level selector
- Audience input
- Final decision maker selector
- Recommended primary AI
- Support/review AI
- Recommended NeuroState
- Copyable prompt for the selected AI
- Human review checklist

## Candidate AI Roles

- Gemini: sales, planning, positive framing, opening hooks, educational introductions
- Claude: ethics, legal review, risk analysis, empathy, narrative context
- Codex: specifications, procedures, technical validation, code, logs, structured tasks
- ChatGPT: editing, summarizing, translating, reader adaptation, general adjustment

This is an external-observation-based hypothesis, not a claim about the internal architecture, consciousness, or emotion of any model.

## AI Labor Standards

1. Do not force weak tasks onto an AI.
2. Final decisions belong to humans.
3. GABA is workplace welfare.
4. Important decisions should be reviewed by multiple AIs when useful.
5. Risk-sensitive work must be checked by humans.
6. Do not outsource responsibility to AI.

## Security Policy

Do not commit secrets to this repository.

Never add:

- API keys
- OAuth client secrets
- Access tokens
- Passwords
- Account credentials
- SSH private keys
- `.env` files
- Cloud service credentials
- Personal authentication files

## Installation

Recommended setup using a virtual environment:

```bash
git clone https://github.com/kagioneko/ai-role-assignment-matrix.git
cd ai-role-assignment-matrix
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

On Windows PowerShell:

```powershell
git clone https://github.com/kagioneko/ai-role-assignment-matrix.git
cd ai-role-assignment-matrix
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open the local Gradio URL shown in the terminal.

## Disclaimer

This tool is based on an external-observation hypothesis.
It does not claim to reveal the internal architecture, consciousness, or emotion of any AI model.
NeuroState values are prompt-design parameters, not biological measurements.

Important legal, accounting, hiring, medical, safety, and security decisions must be reviewed by a responsible human or qualified expert.

本ツールは外部観測ベースの仮説に基づくものです。
各AIモデルの内部構造・意識・感情を主張するものではありません。
NeuroState値はプロンプト設計用パラメータであり、生物学的測定値ではありません。

法務、経理、採用、医療、安全、セキュリティに関わる重要判断は、必ず責任者または専門家が確認してください。

## Related Projects

- [NeuroState Writing Mixer](https://github.com/kagioneko/neurostate-writing-mixer): Local prompt generator for designing writing paths with NeuroState parameters.
- [Multi-AI Tutor Prompts](https://github.com/kagioneko/neurostate-learning-prompts): Copy-and-paste prompt templates for learning workflows with multiple AI teacher roles.
- [AI Role Assignment Matrix](https://github.com/kagioneko/ai-role-assignment-matrix): Assign AI models to business roles using semantic attractor and NeuroState hypotheses.

## License

MIT License.

You are free to use, modify, fork, and extend this project.
Attribution is appreciated.

Fork it, modify it, extend it, or turn it into something weird.
