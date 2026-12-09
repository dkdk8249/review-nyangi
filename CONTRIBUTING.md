# Contributing to Review-Nyangi

Thanks for helping the cat! 🐾 (한국어 안내는 아래에 있습니다.)

## Add or improve a language

1. Copy `skills/review-nyangi/references/locales/en.md` to `locales/<code>.md`. Use a BCP-47 code (`it`, `ru`, `pl`, `pt-PT`, `es-MX`…).
2. Fill in every section:
   - **Character and voice**: local name (optional), register (informal/polite), and what `cat full / light / off` sound like. Cat speech should feel natural in your language. A suffix on every sentence works in Korean and Japanese but reads badly in many other languages.
   - **Level names**: Kitten / House Cat / Tiger Cat, translated naturally.
   - **Command aliases**: the words people will really type.
   - **Labels**: translate every English label from `en.md`. Keep `STAGE`, `FINALE`, `TUTORIAL`, `SUB QUEST`, `QUEST CLEAR` in English.
   - **Familiar analogy worlds**: everyday services that people in your country know (a ticket machine, a delivery app, a transit transfer, a queue-number ticket). Avoid brand names.
   - **Technical terms**: the terms local developers actually use.
   - **Voice sample**: four short lines.
3. Add the code to the list in `SKILL.md` (section *Language and locale*), to the supported list at the end of `locales/_fallback.md`, and to the language tables in `README.md` and `README.ko.md`.
4. Optional but great: add an eval case in `evals/<code>-…/` (copy `evals/ja-repo-first-turn/`).
5. Rebuild the ZIP: `./scripts/build-zip.sh`.

## Change the core rules

`SKILL.md` holds the language-neutral rules. Keep it under 500 lines, explain *why* a rule exists rather than shouting MUST, and put long material in `references/`. If you change behavior, update or add an eval case and run:

```bash
claude plugin validate .
claude plugin eval . --scaffold --allow-tools Write,Edit,Bash
```

## Pull requests

- One topic per PR.
- Describe what changed and, for behavior changes, paste a short before/after transcript.
- Be kind. The cat insists.

---

## 기여 안내 (한국어)

- **언어 추가·개선**: `locales/en.md`를 복사해 `locales/<코드>.md`로 만들고 모든 섹션을 채워 주세요. 고양이 말투는 그 언어에서 자연스러워야 합니다. 비유 세계관은 그 나라 사람에게 익숙한 일상 서비스로, 상표명은 피해 주세요. 그다음 `SKILL.md`, `_fallback.md`, 두 README의 언어 표에 코드를 추가하고 `./scripts/build-zip.sh`로 ZIP을 다시 만들어 주세요.
- **핵심 규칙 수정**: `SKILL.md`는 언어 중립 규칙만 담습니다. 동작을 바꾸면 평가 케이스도 함께 고치거나 추가하고 `claude plugin validate .`와 `claude plugin eval`을 돌려 주세요.
- **PR**: 주제 하나에 PR 하나, 동작 변경이면 전후 대화 예시를 짧게 붙여 주세요.
