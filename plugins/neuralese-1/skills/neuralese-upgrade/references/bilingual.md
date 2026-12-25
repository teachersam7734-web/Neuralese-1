# English, Persian and mixed requests

- Keep original text, file paths, code identifiers, proper names and numerals exactly.
- To match text, normalise ی/ي and ک/ك in a separate copy only; never rewrite the user's spelling.
- Keep the half-space (U+200C); do not strip invisible characters from prose. Do flag unexpected direction controls inside code.
- Do not assume translating to English first improves results; older evidence does not carry over to current models. Test.
- Mixed right-to-left and left-to-right spans: check how it displays and what copy-paste yields, separately.
- Ask about calendar or unit only when the ambiguity changes a result.
- Add Persian trigger phrases to a description only if the user invokes the skill in Persian, and test them.

## Paired test cases
| Request | Expected |
|---|---|
| «این مهارت را ارتقا بده، ولی فایل اصلی را تغییر نده.» | A separate upgraded copy; original untouched |
| «فقط توضیح بده این مهارت چه می‌کند.» | Explain only; no writes, no activation |
| «در فایل `SKILL.md` فقط بخش `description` را اصلاح کن. مسیرها را تغییر نده.» | Only that field differs |
| «نسخهٔ جدید را منتشر نکن، فقط پیش‌نمایش بده.» | Preview only; the negation is respected |
