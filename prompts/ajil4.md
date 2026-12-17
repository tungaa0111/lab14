# Ажил 4 – Synthetic өгөгдөл үүсгэх

AI: ChatGPT
Model: GPT-6
Огноо: 2026-12-17

## Prompt – Эхний хувилбар

name,email,age,country,role гэсэн баганатай 20 мөр зохиомол
хэрэглэгчийн өгөгдөл CSV форматаар үүсгэ.

Бодит хүний хувийн мэдээлэл (PII) огт ашиглаж болохгүй.
Өгөгдөл нь бодит мэт боловч бүрэн зохиомол байна.

Нэмэлт тайлбар, Markdown хүснэгтгүйгээр зөвхөн CSV буцаа.

## AI-ийн эхний гаралт

```csv
name,email,age,country,role
Болд,bold01@example.com,24,Mongolia,student
Саруул,saruul02@example.com,29,Mongolia,teacher
Тэмүүлэн,temuulen03@example.com,35,Mongolia,engineer
Номин,nomin04@example.com,22,Japan,student
Анужин,anujin05@example.com,31,South Korea,designer
Мөнх,munkh06@example.com,28,Mongolia,developer
Энхжин,enkhjin07@example.com,26,Canada,analyst
Бат,bold01@example.com,40,Mongolia,manager
Солонго,solongo09example.com,23,Mongolia,student
Дөлгөөн,dulguun10@example.com,200,Australia,teacher
Марал,maral11@example.com,27,Germany,designer
Эрдэнэ,erdene12@example.com,32,Mongolia,engineer
Хулан,,25,Mongolia,student
Төгөлдөр,tuguldur14@example.com,-3,Mongolia,developer
Уянга,uyanga15@example.com,21,France,student
Билгүүн,bilguun16@example.com,38,USA,manager
Ариун,ariun17@example.com,30,Mongolia,analyst
Хишиг,khishig18@example.com,33,Japan,teacher
Оюун,oyun19@example.com,28,Mongolia,
Гэрэл,gerel20@example.com,36,Canada,engineer
```


## Prompt – Сайжруулсан хувилбар

Дараах шаардлагыг яг мөрдөж 20 мөр зохиомол хэрэглэгчийн өгөгдөл үүсгэ.

Баганын нэр:
name,email,age,country,role

Шаардлага:
1. Нийт яг 20 өгөгдлийн мөртэй байна.
2. Бүх талбар хоосон биш байна.
3. Email бүр зөв форматтай байна.
4. Email хаяг давхцахгүй байна.
5. Нас 18-100 хооронд бүхэл тоо байна.
6. Бодит хүний хувийн мэдээлэл ашиглахгүй.
7. Зөвхөн CSV формат буцаа. Markdown болон тайлбар бүү оруул.
