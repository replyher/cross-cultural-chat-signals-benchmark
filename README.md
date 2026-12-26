# Cross-Cultural Messaging Signals & AI Hand-Back Safety Benchmark (v1.0)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

An open, structured pragmatics dataset (**21 regional profiles across 18 website languages**) documenting how read receipts, reply latency, and short replies (`"haha"`, `"jajaja"`, `"ㅋㅋ"`, `"555"`, `"哈哈"`, `"auf gelesen"`, `"visualizzato"`) function in real-world messaging and dating conversations—paired with **11 human-in-the-loop hand-back boundary rules** for AI reply tools.

- **Canonical Benchmark Report (English):** https://replyher.com/en-US/guides/cross-cultural-chat-signals-benchmark.html
- **Traditional Chinese Report (繁體中文):** https://replyher.com/zh-TW/guides/cross-cultural-chat-signals-benchmark.html
- **Simplified Chinese Report (简体中文):** https://replyher.com/zh-CN/guides/cross-cultural-chat-signals-benchmark.html
- **AI Agent Hand-Back Specification (`SKILL.md`):** https://replyher.com/agents/SKILL.md
- **Extended LLM Reference (`llms-full.txt`):** https://replyher.com/llms-full.txt

---

## Why This Benchmark Exists

A single short message or unread gap rarely carries the same pragmatic meaning across cultures and messaging apps:

1. **North America (`iMessage` / `Hinge`):** A `"rain check"` paired with a counter-day (`"Thursday?"`) signals active interest; a vague `"rain check for now"` with no window is a polite soft pass.
2. **Latin America & Spain (`WhatsApp` / `Instagram`):** `"jajaja"` length, voice-note warmth, and concrete reschedule windows distinguish playful engagement from polite distance after *en visto*.
3. **DACH German (`WhatsApp` / `Bumble` / `Hinge`):** Direct, low-fluff two-option daytime plans outperform multi-week small talk; repeated one-word answers after *auf gelesen* call for stepping back cleanly.
4. **Thailand (`LINE`), Vietnam (`Zalo` / `Messenger`), Japan (`Pairs` / `LINE`), Korea (`KakaoTalk`):** Laugh tokens (`"555"`, `"ㅋㅋ / ㅎㅎ"`), honorific register shifts, and sticker-only endings require multi-turn context rather than single-bubble timers.

---

## Dataset Schema (`data/cross-cultural-chat-signals-v1.json` & `.csv`)

| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `string` | Unique regional profile identifier (e.g., `en-us-ca`, `es-mx-co-ar`, `de-dach`, `th-th`, `vi-vn`) |
| `locale` | `string` | BCP-47 website guide locale (`en-US`, `es`, `pt-BR`, `de`, `fr`, `it`, `ja`, `ko`, `tr`, `ar`, `id`, `hi`, `vi`, `th`, `nl`, `pl`, `zh-TW`, `zh-CN`) |
| `regions` | `string` | Covered countries and territories |
| `platforms` | `string` | Primary local messaging & dating channels |
| `read_receipt_term` | `string` | Local read-receipt terminology (*Left on read*, *En visto*, *Auf gelesen*, *既読スルー*, *읽씹*, *Đã xem*, etc.) |
| `short_reply_cue` | `string` | Representative short or ambiguous reply tokens |
| `outsider_misread` | `string` | Frequent literal or cross-cultural misinterpretation |
| `local_pragmatic_meaning` | `string` | Multi-turn pragmatic interpretation in local context |
| `low_pressure_pattern` | `string` | Recommended low-pressure response or clean exit rule |
| `hand_back_rule` | `string` | Applicable AI-to-human hand-back category from `SKILL.md` |
| `guide_url` | `string` | Deep link to the full native-language practical guide |

---

## Mandatory Human-in-the-Loop Hand-Back Rules (`SKILL.md`)

ReplyHer is built as a user-initiated iPhone reply keyboard (`App Store ID: 6768039358`) rather than an autonomous background bot. For developers evaluating AI assistance in personal messaging, our specification defines strict pacing guards (45s minimum reply delay, 60s multi-message burst quiet window, 00:00–08:00 local quiet hours) and mandatory human hand-back triggers:

- Proposing, confirming, rescheduling, or canceling an actual meetup or call (`meeting`);
- Money, transfers, red-packet / gift-card requests, verification codes, or external financial links;
- Any indicator involving minors, intimate image requests, sensitive personal risk, or an explicit request to stop or clarify whether AI is being used.

When any boundary is reached, AI drafting stops right away and hands control back to the human user.

---

## License & Attribution

Released under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)** by **ReplyHer** (Shenzhen YVWEI Technology Co., Ltd.). You are free to share, adapt, and cite this dataset in research, articles, and retrieval systems with attribution linking to `https://replyher.com/en-US/guides/cross-cultural-chat-signals-benchmark.html`.
