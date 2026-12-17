# Ажил 3 – Playwright self-healing locator

AI: ChatGPT
Model: GPT-6
Огноо: 2026-12-17

## Ашигласан prompt

Доорх хоёр HTML хувилбарыг харьцуулж үз.

v1 хувилбарт товч нь id="loginBtn" гэсэн ID-тай.
v2 хувилбарт ID байхгүй болсон боловч товчны текст нь
"Нэвтрэх", class нь "btn btn-primary" болсон.

Хуучин #loginBtn локатор яагаад ажиллахгүй байгааг тайлбарла.
v2 хувилбарт ажиллах шинэ CSS локатор санал болго.
Мөн getByRole ашигласан семантик локатор санал болго.

## AI-ийн санал

CSS locator:
form.auth-form button.btn-primary

Semantic locator:
getByRole('button', { name: 'Нэвтрэх' })