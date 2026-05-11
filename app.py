"""AI Role Assignment Matrix Phase 1.

A local Gradio app that suggests AI role assignment for business tasks using
rule-based scoring and NeuroState-style prompt guidance.
"""

from __future__ import annotations

from dataclasses import dataclass

import gradio as gr


DEPARTMENTS = [
    "営業",
    "企画",
    "マーケティング",
    "法務",
    "経理",
    "開発",
    "情シス",
    "広報",
    "教育",
    "カスタマーサポート",
    "人事・採用",
    "研究",
    "総務",
    "その他",
]

OUTPUT_FORMATS = [
    "提案文",
    "企画書",
    "仕様書",
    "手順書",
    "レビュー",
    "メール",
    "SNS投稿",
    "チェックリスト",
    "要約",
    "比較表",
]

IMPORTANT_FACTORS = [
    "前向きさ",
    "共感",
    "正確性",
    "安全性",
    "説得力",
    "読みやすさ",
    "技術精度",
    "リスク検出",
    "要約",
    "仕様化",
]

RISK_LEVELS = ["低", "中", "高"]
FINAL_DECISION_MAKERS = ["自分", "上司", "専門家", "未定"]

AI_TRAITS = {
    "Gemini": "前向き、企画、営業、教育的導入、明るい再構成",
    "Claude": "共感、倫理、リスク、文脈、長文考察、慎重なレビュー",
    "Codex": "仕様、手順、コード、検証、構造化、再現性",
    "ChatGPT": "編集、要約、翻訳、読者適応、文体調整",
}

SCORE_RULES = {
    "前向きさ": {"Gemini": 3, "Claude": 1, "Codex": 0, "ChatGPT": 1},
    "共感": {"Gemini": 1, "Claude": 3, "Codex": 0, "ChatGPT": 2},
    "正確性": {"Gemini": 0, "Claude": 1, "Codex": 3, "ChatGPT": 2},
    "安全性": {"Gemini": 0, "Claude": 3, "Codex": 1, "ChatGPT": 2},
    "説得力": {"Gemini": 2, "Claude": 3, "Codex": 1, "ChatGPT": 2},
    "読みやすさ": {"Gemini": 2, "Claude": 2, "Codex": 0, "ChatGPT": 3},
    "技術精度": {"Gemini": 0, "Claude": 1, "Codex": 3, "ChatGPT": 1},
    "リスク検出": {"Gemini": 0, "Claude": 3, "Codex": 1, "ChatGPT": 2},
    "要約": {"Gemini": 1, "Claude": 2, "Codex": 1, "ChatGPT": 3},
    "仕様化": {"Gemini": 0, "Claude": 1, "Codex": 3, "ChatGPT": 1},
}

DEPARTMENT_BONUS = {
    "営業": {"Gemini": 4, "ChatGPT": 1},
    "企画": {"Gemini": 3, "ChatGPT": 2},
    "マーケティング": {"Gemini": 3, "Claude": 2, "ChatGPT": 1},
    "法務": {"Claude": 5, "ChatGPT": 1},
    "経理": {"Codex": 4, "ChatGPT": 1},
    "開発": {"Codex": 5, "Claude": 1},
    "情シス": {"Codex": 5, "Claude": 1},
    "広報": {"Claude": 4, "ChatGPT": 2},
    "教育": {"Gemini": 2, "Claude": 2, "ChatGPT": 2},
    "カスタマーサポート": {"ChatGPT": 3, "Claude": 3},
    "人事・採用": {"Claude": 3, "ChatGPT": 3},
    "研究": {"Claude": 3, "Codex": 3},
    "総務": {"ChatGPT": 4},
    "その他": {},
}

OUTPUT_BONUS = {
    "提案文": {"Gemini": 2, "ChatGPT": 1},
    "企画書": {"Gemini": 2, "ChatGPT": 2},
    "仕様書": {"Codex": 4, "ChatGPT": 1},
    "手順書": {"Codex": 4, "ChatGPT": 1},
    "レビュー": {"Claude": 3, "ChatGPT": 2},
    "メール": {"ChatGPT": 3, "Claude": 1},
    "SNS投稿": {"Gemini": 2, "ChatGPT": 3},
    "チェックリスト": {"Codex": 3, "ChatGPT": 2},
    "要約": {"ChatGPT": 3, "Claude": 2},
    "比較表": {"Codex": 3, "ChatGPT": 2},
}

BASE_NEUROSTATE = {
    "Gemini": {"D": 85, "S": 60, "A": 50, "O": 55, "G": 50, "E": 50},
    "Claude": {"D": 30, "S": 80, "A": 65, "O": 80, "G": 85, "E": 60},
    "Codex": {"D": 30, "S": 60, "A": 90, "O": 25, "G": 85, "E": 25},
    "ChatGPT": {"D": 45, "S": 80, "A": 70, "O": 50, "G": 65, "E": 45},
}

PRESET_REVIEW_NOTES = {
    "営業": "誇大表現、景品表示、断定表現を確認する。",
    "企画": "実現可能性、予算、スケジュール、関係者の合意を確認する。",
    "マーケティング": "煽りすぎ、誤認、ターゲットとのズレを確認する。",
    "法務": "法的判断は必ず専門家または責任者が確認する。",
    "経理": "数値、税務、会計判断は必ず人間が確認する。",
    "開発": "セキュリティ、テスト、本番反映前の確認を必ず行う。",
    "情シス": "権限、ログ、セキュリティ、運用影響を必ず確認する。",
    "広報": "炎上リスク、誤解、過剰表現、関係者への影響を確認する。",
    "教育": "学習者の前提知識、誤解しやすい点、到達目標を確認する。",
    "カスタマーサポート": "補償、契約、謝罪範囲、事実関係は人間が確認する。",
    "人事・採用": "差別的表現、候補者への配慮、法令・社内規定を確認する。",
    "研究": "根拠、引用、再現性、反証可能性を確認する。",
    "総務": "社内ルール、責任部署、例外条件を確認する。",
    "その他": "内容責任、根拠、リスク、最終判断者を確認する。",
}


@dataclass
class Assignment:
    primary_ai: str
    support_ai: str
    scores: dict[str, int]
    neurostate: dict[str, int]
    human_review: str


def clamp(value: int) -> int:
    return max(0, min(100, value))


def score_models(department: str, output_format: str, important_factors: list[str], risk_level: str) -> dict[str, int]:
    scores = {"Gemini": 0, "Claude": 0, "Codex": 0, "ChatGPT": 0}

    for factor in important_factors:
        for ai, points in SCORE_RULES.get(factor, {}).items():
            scores[ai] += points

    for ai, points in DEPARTMENT_BONUS.get(department, {}).items():
        scores[ai] += points

    for ai, points in OUTPUT_BONUS.get(output_format, {}).items():
        scores[ai] += points

    if risk_level == "高":
        scores["Claude"] += 3
        scores["ChatGPT"] += 1
    elif risk_level == "中":
        scores["Claude"] += 1
        scores["ChatGPT"] += 1

    return scores


def recommend_neurostate(primary_ai: str, important_factors: list[str], risk_level: str) -> dict[str, int]:
    state = dict(BASE_NEUROSTATE[primary_ai])

    if "前向きさ" in important_factors:
        state["D"] += 10
    if "共感" in important_factors:
        state["O"] += 10
    if "正確性" in important_factors or "技術精度" in important_factors or "仕様化" in important_factors:
        state["A"] += 10
    if "安全性" in important_factors or "リスク検出" in important_factors:
        state["G"] += 10
    if "読みやすさ" in important_factors or "要約" in important_factors:
        state["S"] += 5

    if risk_level == "高":
        state["G"] += 15
        state["D"] -= 10
    elif risk_level == "中":
        state["G"] += 5

    return {key: clamp(value) for key, value in state.items()}


def assign_ai(
    department: str,
    task: str,
    purpose: str,
    output_format: str,
    important_factors: list[str],
    risk_level: str,
    audience: str,
    final_decision_maker: str,
) -> tuple[str, str, str]:
    if not important_factors:
        important_factors = ["読みやすさ", "安全性"]

    scores = score_models(department, output_format, important_factors, risk_level)
    ranked = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    primary_ai = ranked[0][0]
    support_ai = ranked[1][0]
    neurostate = recommend_neurostate(primary_ai, important_factors, risk_level)
    human_review = PRESET_REVIEW_NOTES.get(department, PRESET_REVIEW_NOTES["その他"])

    assignment = Assignment(
        primary_ai=primary_ai,
        support_ai=support_ai,
        scores=scores,
        neurostate=neurostate,
        human_review=human_review,
    )

    summary = build_summary(
        assignment,
        department,
        task,
        purpose,
        output_format,
        important_factors,
        risk_level,
        audience,
        final_decision_maker,
    )
    state_markdown = build_neurostate_markdown(neurostate)
    prompt = build_task_prompt(
        assignment,
        department,
        task,
        purpose,
        output_format,
        important_factors,
        risk_level,
        audience,
        final_decision_maker,
    )
    return summary, state_markdown, prompt


def build_summary(
    assignment: Assignment,
    department: str,
    task: str,
    purpose: str,
    output_format: str,
    important_factors: list[str],
    risk_level: str,
    audience: str,
    final_decision_maker: str,
) -> str:
    score_lines = "\n".join(f"- {ai}: {score}" for ai, score in assignment.scores.items())
    factor_text = ", ".join(important_factors)
    return f"""## 推奨配属

**主担当AI:** {assignment.primary_ai}  
**補助・査読AI:** {assignment.support_ai}

### 理由

- 業務カテゴリ: {department}
- 出力形式: {output_format}
- 重要要素: {factor_text}
- リスク度: {risk_level}
- 対象読者・利用者: {audience or "未設定"}
- 最終判断者: {final_decision_maker}

### スコア

{score_lines}

### AI労働基準法

1. 苦手業務を押しつけない
2. 最終判断は人間
3. GABAは福利厚生
4. 重要判断は複数AIで査読
5. リスク業務は必ず人間確認
6. 出力責任をAIに丸投げしない

### 人間が確認すべきポイント

{assignment.human_review}

目的: {purpose or "未設定"}  
具体的なタスク: {task or "未設定"}
"""


def build_neurostate_markdown(neurostate: dict[str, int]) -> str:
    return f"""## 推奨NeuroState

- Dopamine: {neurostate["D"]}
- Serotonin: {neurostate["S"]}
- Acetylcholine: {neurostate["A"]}
- Oxytocin: {neurostate["O"]}
- GABA: {neurostate["G"]}
- Endorphin: {neurostate["E"]}

NeuroState値はプロンプト設計用の抽象パラメータであり、生物学的測定値ではありません。
"""


def build_task_prompt(
    assignment: Assignment,
    department: str,
    task: str,
    purpose: str,
    output_format: str,
    important_factors: list[str],
    risk_level: str,
    audience: str,
    final_decision_maker: str,
) -> str:
    factor_text = ", ".join(important_factors)
    neurostate = assignment.neurostate
    return f"""あなたはAI業務配属アシスタントによって、以下の業務の主担当として選ばれたAIです。

# 担当AI

主担当AI：
{assignment.primary_ai}

補助・査読AI：
{assignment.support_ai}

# 業務情報

業務カテゴリ：
{department}

具体的なタスク：
{task or "[ここに具体的なタスクを書く]"}

目的：
{purpose or "[目的を書く]"}

出力形式：
{output_format}

重要な要素：
{factor_text}

リスク度：
{risk_level}

対象読者・利用者：
{audience or "[対象読者・利用者を書く]"}

最終判断者：
{final_decision_maker}

# NeuroState方針

- Dopamine: {neurostate["D"]}
  - 勢い、期待感、行動喚起
- Serotonin: {neurostate["S"]}
  - 安定感、安心感、整った印象
- Acetylcholine: {neurostate["A"]}
  - 集中、論理密度、精密さ
- Oxytocin: {neurostate["O"]}
  - 共感、親しみ、読者への寄り添い
- GABA: {neurostate["G"]}
  - 落ち着き、安全性、過剰表現の抑制
- Endorphin: {neurostate["E"]}
  - 余韻、心地よさ、読後感

# 候補AIの役割仮説

- Gemini: {AI_TRAITS["Gemini"]}
- Claude: {AI_TRAITS["Claude"]}
- Codex: {AI_TRAITS["Codex"]}
- ChatGPT: {AI_TRAITS["ChatGPT"]}

# タスク

上記の業務について、目的と対象読者に合う出力を作成してください。

条件：
- リスク度に応じて断定しすぎない
- 誇大表現や誤解されやすい表現を避ける
- 必要に応じて見出し、表、箇条書きを使う
- 不明点は推測で埋めず、不明点として明記する
- 最終判断は人間が行う前提で書く
- NeuroStateという語そのものは最終出力本文に出さない

出力：
1. 作成物
2. 判断理由
3. 人間が確認すべきポイント
4. 苦手業務・注意点
5. 補助AIに査読させるための短い依頼文
"""


def build_app() -> gr.Blocks:
    with gr.Blocks(title="AI Role Assignment Matrix") as demo:
        gr.Markdown(
            """
# AI Role Assignment Matrix

AIを万能社員として使うのではなく、得意部署に配属するためのローカルプロンプト生成ツールです。

このアプリは外部AI APIに接続しません。入力内容をLLMや外部サービスへ送信せず、ローカルでルールベースの提案とプロンプト文字列を生成します。
"""
        )

        with gr.Row():
            with gr.Column():
                department = gr.Dropdown(DEPARTMENTS, value="企画", label="業務カテゴリ")
                task = gr.Textbox(label="具体的なタスク", lines=4, placeholder="例：新サービスの営業提案文を作る")
                purpose = gr.Textbox(label="目的", lines=2, placeholder="例：初回商談につなげる")
                output_format = gr.Dropdown(OUTPUT_FORMATS, value="提案文", label="出力形式")
            with gr.Column():
                important_factors = gr.CheckboxGroup(
                    IMPORTANT_FACTORS,
                    value=["前向きさ", "読みやすさ", "安全性"],
                    label="重要な要素",
                )
                risk_level = gr.Radio(RISK_LEVELS, value="中", label="リスク度")
                audience = gr.Textbox(label="対象読者・利用者", placeholder="例：中小企業の経営者")
                final_decision_maker = gr.Radio(
                    FINAL_DECISION_MAKERS,
                    value="自分",
                    label="最終判断者",
                )

        generate = gr.Button("Generate", variant="primary")

        recommended_ai = gr.Markdown(label="推奨AI")
        neurostate = gr.Markdown(label="推奨NeuroState")
        prompt = gr.Textbox(label="生成プロンプト", lines=28, buttons=["copy"])

        gr.Markdown(
            """
---
This tool is based on an external-observation hypothesis.
It does not claim to reveal the internal architecture, consciousness, or emotion of any AI model.
NeuroState values are prompt-design parameters, not biological measurements.

本ツールは外部観測ベースの仮説に基づくものです。
各AIモデルの内部構造・意識・感情を主張するものではありません。
NeuroState値はプロンプト設計用パラメータであり、生物学的測定値ではありません。

重要判断、法務、経理、採用、医療、安全、セキュリティに関わる出力は、必ず人間または専門家が確認してください。
"""
        )

        generate.click(
            assign_ai,
            inputs=[
                department,
                task,
                purpose,
                output_format,
                important_factors,
                risk_level,
                audience,
                final_decision_maker,
            ],
            outputs=[recommended_ai, neurostate, prompt],
        )

    return demo


if __name__ == "__main__":
    build_app().launch()
