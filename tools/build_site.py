#!/usr/bin/env python3
"""Builds the showcase site: index.html (English) and ru/index.html (Russian).

Both pages share one template; edit the texts in EN / RU below and run:
    python3 tools/build_site.py
Styles: assets/site.css. Map picker and form: assets/site.js.
Words in [square brackets] are placeholders still to be filled in.
"""
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mathmindonlinekids.github.io"
EMAIL = ""  # e.g. "hello@mathmindonline.com"; shown in the footer when filled
WHATSAPP = ""  # e.g. "+1 555 123 4567"
SHOW_REVIEWS = False  # turn on once there are real parent reviews in EN/RU["reviews"]  # change to https://mathmindonline.com once the domain points here

EN = dict(
    lang="en", path="/", other_path="/ru/",
    title="MathMind Online: 1-on-1 math lessons by your state's standards",
    desc="Private 1-on-1 online math lessons for kids, built on your state's standards, with olympiad prep. Book a free diagnostic.",
    navMap="Your state map", navHow="How it works", navTeachers="Your teacher", navOly="Olympiad", navFaq="FAQ",
    signIn="Sign in", ctaShort="Free diagnostic",
    eyebrow="Online math school · grades 3–4 · 1-on-1",
    heroTitle1="Math that follows your state.", heroTitle2="A teacher who follows your child.",
    heroSub="Private 1-on-1 lessons built on your state’s standards, with MathMind depth on top and a path to math olympiads for kids who want more.",
    ctaMain="Book a free diagnostic", ctaMap="See your state’s map",
    chip1="1-on-1 lessons, same teacher", chip2="Your state’s standards", chip3="Olympiad prep",
    photoPh="Teacher photo", heroCardName="Madina", heroCardRole="Founder and teacher · math & olympiads",
    heroCardMap="Your child’s skill map", exampleNote="Example map. Your child gets a real one after the diagnostic.",
    hs=[("m", "Meaning of multiplication", "NC 3.OA.1", ""), ("p", "Two-step word problems", "NC 3.OA.8", ""),
        ("n", "Fractions on a number line", "NC 3.NF.2", ""), ("p", "Bar models", "MathMind+", "core"),
        ("n", "Working backwards", "Olympiad Galaxy", "oly")],
    whyTitle="Three things you won’t find together anywhere else",
    why1T="Only your child in the lesson", why1D="Every lesson is 1-on-1 with the same teacher. No groups, no waiting for others, no getting lost in the back row.",
    why2T="Built on your state’s standards", why2D="We map what your child learns at school this year, standard by standard, so lessons help with real homework and state tests.",
    why3T="Room to go further", why3D="MathMind adds the depth of the Russian math tradition and olympiad problem solving when your child is ready for it.",
    mapEyebrow="Your state map", mapTitle="See what your child learns this year, and what we add on top",
    mapSub="Pick a state. After the free diagnostic, your child’s own map shows what they have mastered, what they are working on, and what comes next.",
    mapPick="Choose a state", pNC="North Carolina · Grade 3", pFL="Florida · Grade 4", pOther="Another state",
    colState="School program", colCore="MathMind+", colCoreSub="Thinking tools ahead of the school program",
    colOly="Olympiad", colOlySub="Problem-solving techniques for competitions",
    otherTitle="We build the map for your state", otherText="Tell us your state and grade in the form. Your child’s teacher prepares the map from your state’s standards before the first lesson.",
    legM="Mastered", legP="Working on it", legN="Next up", mapCta="Find out where my child is on the map",
    howTitle="How it works", howSub="From a short request to a personal plan in about a week.",
    steps=[("Leave a request", "Two minutes: your child’s grade, state and goal."),
           ("Free diagnostic", "A 30–40 minute 1-on-1 video session. Half math, half getting to know your child."),
           ("Get the skill map", "You receive your child’s map by your state’s standards, with a plan. It is yours to keep."),
           ("Trial lesson and plan", "Meet the teacher in a real lesson, pick a schedule, and get access to your parent account.")],
    howNote="No obligation. The skill map stays with you even if you decide not to continue.",
    teachTitle="Meet your teacher", teachSub="Every lesson is taught by the founder of MathMind, so your child always works with someone who knows how they think.", videoPh="Photo",
    teachers=[("Madina", "Founder and teacher of MathMind Online", "Teaches every lesson herself: school math by your state’s standards, the depth of the Russian math school, and olympiad problem solving.")],
    olyEyebrow="Olympiad track", olyTitle="From school math to math competitions, on one personal path",
    olySub="Group programs teach olympiad math to a whole class. We prepare your child 1-on-1, at their own pace.",
    ladder=[("School program.", "Confident with every standard for the grade."),
            ("MathMind+.", "Equations, bar models and mental math ahead of school."),
            ("Olympiad.", "Logic, counting and non-standard problems for competitions.")],
    potwLabel="Problem of the week",
    potw="Mia thought of a number. She multiplied it by 3, subtracted 4, and got 11. What was her number?",
    potwShow="Show the solution",
    potwAnswer="Work backwards: 11 + 4 = 15, then 15 ÷ 3 = 5. Mia’s number is 5. Working backwards is one of the first olympiad techniques we teach.",
    olyCta="Start with a free diagnostic",
    revTitle="What parents say",
    reviews=[("[Real parent review: what changed for the child after a few months.]", "[Parent name]", "[State · grade]"),
             ("[Real parent review: about the teacher and the 1-on-1 format.]", "[Parent name]", "[State · grade]"),
             ("[Real parent review: an olympiad result or new confidence.]", "[Parent name]", "[State · grade]")],
    faqTitle="Questions parents ask",
    faq=[("How much does it cost?", "It depends on how many lessons a week fit your child. We go over the options after the free diagnostic, once we know the plan."),
         ("What happens in the free diagnostic?", "A 30–40 minute video session with a teacher. Your child solves problems at their level, and you get a skill map and a plan afterwards."),
         ("Which states do you cover?", "Our students today are in North Carolina and Florida. For any other state we build the program from that state’s standards. Tell us your state in the form."),
         ("What grades do you teach?", "Right now we teach grades 3 and 4. Leave a request if your child is in another grade and we will tell you what we can offer."),
         ("Do you prepare for math competitions?", "Yes. The olympiad track covers techniques used in Math Kangaroo and similar competitions, 1-on-1.")],
    bookTitle="Book a free diagnostic", bookSub="We will contact you to choose a time that works for your family.",
    bookList=["30–40 minutes, 1-on-1, online", "A skill map by your state’s standards", "No obligation"],
    fParent="Parent’s name", fEmail="Email", fPhone="Phone or WhatsApp", fGrade="Child’s grade", fState="State", fTz="Time zone",
    fGoal="Main goal", g1="Catch up", g2="Get ahead", g3="Olympiads",
    fSubmit="Book my free diagnostic", fNote="We only use your contact details to schedule the diagnostic.",
    fErr="Something went wrong. Please try again in a minute.",
    sentTitle="Thank you! Request received.", sentText="We will contact you soon to choose a time for the diagnostic.",
    footTag="1-on-1 math lessons by your state’s standards", langLabel="Language",
)

RU = dict(
    lang="ru", path="/ru/", other_path="/",
    title="MathMind Online: уроки математики 1-на-1 по стандартам вашего штата",
    desc="Личные онлайн-уроки математики для детей в США по стандартам вашего штата и подготовка к олимпиадам. Бесплатная диагностика.",
    navMap="Карта штата", navHow="Как это работает", navTeachers="Учитель", navOly="Олимпиады", navFaq="Вопросы",
    signIn="Войти", ctaShort="Бесплатная диагностика",
    eyebrow="Онлайн-школа математики · 3–4 класс · 1-на-1",
    heroTitle1="Математика по стандартам вашего штата.", heroTitle2="Учитель, который ведёт именно вашего ребёнка.",
    heroSub="Личные уроки 1-на-1 по стандартам вашего штата, с глубиной программы MathMind и путём к олимпиадам для тех, кто хочет большего.",
    ctaMain="Записаться на бесплатную диагностику", ctaMap="Карта вашего штата",
    chip1="Уроки 1-на-1, один учитель", chip2="Стандарты вашего штата", chip3="Подготовка к олимпиадам",
    photoPh="Фото учителя", heroCardName="Мадина", heroCardRole="Основатель и учитель · математика и олимпиады",
    heroCardMap="Карта навыков ребёнка", exampleNote="Пример карты. Настоящую ребёнок получит после диагностики.",
    hs=[("m", "Смысл умножения", "NC 3.OA.1", ""), ("p", "Задачи в два действия", "NC 3.OA.8", ""),
        ("n", "Дроби на числовой прямой", "NC 3.NF.2", ""), ("p", "Схемы-отрезки", "MathMind+", "core"),
        ("n", "Решение с конца", "Olympiad Galaxy", "oly")],
    whyTitle="Три вещи, которые больше нигде не встречаются вместе",
    why1T="На уроке только ваш ребёнок", why1D="Каждый урок 1-на-1 с одним и тем же учителем. Без групп, без ожидания других, без «задней парты».",
    why2T="По стандартам вашего штата", why2D="Мы раскладываем школьную программу этого года по стандартам, поэтому уроки помогают и с домашкой, и со школьными тестами.",
    why3T="Можно идти дальше", why3D="MathMind добавляет глубину русской математической школы и олимпиадные задачи, когда ребёнок готов.",
    mapEyebrow="Карта штата", mapTitle="Что ребёнок проходит в этом году и что мы добавляем сверху",
    mapSub="Выберите штат. После бесплатной диагностики карта ребёнка покажет, что он уже освоил, над чем работает и что дальше.",
    mapPick="Выберите штат", pNC="Северная Каролина · 3 класс", pFL="Флорида · 4 класс", pOther="Другой штат",
    colState="Школьная программа", colCore="MathMind+", colCoreSub="Инструменты мышления раньше школьной программы",
    colOly="Олимпиада", colOlySub="Приёмы решения олимпиадных задач",
    otherTitle="Соберём карту для вашего штата", otherText="Укажите штат и класс в заявке. Учитель подготовит карту по стандартам вашего штата до первого урока.",
    legM="Освоено", legP="В работе", legN="Дальше", mapCta="Узнать, где мой ребёнок на карте",
    howTitle="Как это работает", howSub="От короткой заявки до личного плана примерно за неделю.",
    steps=[("Оставьте заявку", "Две минуты: класс, штат и цель."),
           ("Бесплатная диагностика", "30–40 минут по видео 1-на-1. Половина математика, половина знакомство."),
           ("Карта навыков", "Вы получаете карту ребёнка по стандартам штата и план. Она остаётся у вас."),
           ("Пробный урок и план", "Знакомство с учителем на настоящем уроке, расписание и доступ в кабинет родителя.")],
    howNote="Без обязательств. Карта навыков остаётся у вас, даже если вы решите не продолжать.",
    teachTitle="Ваш учитель", teachSub="Все уроки ведёт основатель MathMind, поэтому ребёнок всегда занимается с человеком, который знает, как он думает.", videoPh="Фото",
    teachers=[("Мадина", "Основатель и учитель MathMind Online", "Сама ведёт каждый урок: школьная математика по стандартам вашего штата, глубина русской математической школы и олимпиадные задачи.")],
    olyEyebrow="Олимпиадный трек", olyTitle="От школьной математики до олимпиад, по одному личному маршруту",
    olySub="Групповые программы учат олимпиадам целый класс. Мы готовим вашего ребёнка 1-на-1, в его темпе.",
    ladder=[("Школьная программа.", "Уверенно по всем стандартам класса."),
            ("MathMind+.", "Уравнения, схемы и устный счёт раньше школы."),
            ("Олимпиада.", "Логика, подсчёт вариантов и нестандартные задачи.")],
    potwLabel="Задача недели",
    potw="Мия задумала число, умножила его на 3, вычла 4 и получила 11. Какое число она задумала?",
    potwShow="Показать решение",
    potwAnswer="Идём с конца: 11 + 4 = 15, потом 15 : 3 = 5. Мия задумала 5. Решение с конца это один из первых олимпиадных приёмов, которым мы учим.",
    olyCta="Начать с бесплатной диагностики",
    revTitle="Отзывы родителей",
    reviews=[("[Настоящий отзыв: что изменилось у ребёнка за несколько месяцев.]", "[Имя родителя]", "[Штат · класс]"),
             ("[Настоящий отзыв: об учителе и формате 1-на-1.]", "[Имя родителя]", "[Штат · класс]"),
             ("[Настоящий отзыв: олимпиадный результат или уверенность.]", "[Имя родителя]", "[Штат · класс]")],
    faqTitle="Частые вопросы",
    faq=[("Сколько это стоит?", "Зависит от того, сколько уроков в неделю подходит ребёнку. Варианты обсуждаем после бесплатной диагностики, когда план уже понятен."),
         ("Что происходит на диагностике?", "30–40 минут по видео с учителем. Ребёнок решает задачи своего уровня, а вы потом получаете карту навыков и план."),
         ("Какие штаты вы охватываете?", "Сейчас наши ученики из Северной Каролины и Флориды. Для любого другого штата строим программу по его стандартам. Укажите штат в заявке."),
         ("С какими классами вы работаете?", "Сейчас мы работаем с 3 и 4 классом. Если ребёнок в другом классе, оставьте заявку, и мы расскажем, что можем предложить."),
         ("Готовите к олимпиадам?", "Да. Олимпиадный трек охватывает приёмы Math Kangaroo и похожих конкурсов, 1-на-1.")],
    bookTitle="Запишитесь на бесплатную диагностику", bookSub="Мы свяжемся с вами и подберём удобное время.",
    bookList=["30–40 минут, 1-на-1, онлайн", "Карта навыков по стандартам штата", "Без обязательств"],
    fParent="Имя родителя", fEmail="Email", fPhone="Телефон или WhatsApp", fGrade="Класс ребёнка", fState="Штат", fTz="Часовой пояс",
    fGoal="Главная цель", g1="Подтянуть", g2="Обогнать программу", g3="Олимпиады",
    fSubmit="Записаться на диагностику", fNote="Контакты используем только чтобы договориться о диагностике.",
    fErr="Не получилось отправить. Попробуйте ещё раз через минуту.",
    sentTitle="Спасибо! Заявка получена.", sentText="Мы скоро свяжемся с вами, чтобы выбрать время диагностики.",
    footTag="Уроки математики 1-на-1 по стандартам вашего штата", langLabel="Язык",
)

PLAY = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'


def lists(t):
    e = escape
    out = {}
    out["heroSkills"] = "\n".join(
        f'<li><span class="dot {s}" aria-hidden="true"></span><span class="name">{e(n)}</span><span class="tag {c}">{e(tag)}</span></li>'
        for s, n, tag, c in t["hs"])
    out["stepsHtml"] = "\n".join(
        f'<li class="step"><span class="n">{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></li>'
        for i, (a, b) in enumerate(t["steps"], 1))
    out["teachersHtml"] = "\n".join(
        f'<article class="card teacher"><div class="media ph" role="img" aria-label="{e(t["videoPh"])}"><span>{e(t["videoPh"])}</span></div>'
        f'<div class="body"><h3>{e(n)}</h3><p class="role">{e(r)}</p><p>{e(d)}</p></div></article>'
        for n, r, d in t["teachers"])
    out["ladderHtml"] = "\n".join(
        f'<li><span class="n">{i}</span><span><b>{e(a)}</b> <span class="d">{e(b)}</span></span></li>'
        for i, (a, b) in enumerate(t["ladder"], 1))
    out["reviewsHtml"] = "\n".join(
        f'<figure class="card review"><blockquote>{e(q)}</blockquote><figcaption><b>{e(w)}</b> <span>· {e(p)}</span></figcaption></figure>'
        for q, w, p in t["reviews"])
    out["faqHtml"] = "\n".join(
        f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t["faq"])
    out["bookListHtml"] = "\n".join(f"<li>{e(x)}</li>" for x in t["bookList"])
    out["gradeOptions"] = "".join(
        f'<option{" selected" if g == "3" else ""}>{g}</option>' for g in ["K", "1", "2", "3", "4", "5", "6", "7", "8"])
    out["langEn"] = '<span aria-current="true">EN</span>' if t["lang"] == "en" else '<a href="/" hreflang="en" lang="en">EN</a>'
    out["langRu"] = '<span aria-current="true">RU</span>' if t["lang"] == "ru" else '<a href="/ru/" hreflang="ru" lang="ru">RU</a>'
    out["site"] = SITE
    c = []
    if EMAIL:
        c.append(f'<a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>')
    if WHATSAPP:
        digits = "".join(ch for ch in WHATSAPP if ch.isdigit())
        c.append(f'<a href="https://wa.me/{digits}">WhatsApp {e(WHATSAPP)}</a>')
    out["contacts"] = "".join(c)
    out["reviewsSection"] = (
        f'<section class="sec">\n<div class="wrap stack">\n  <h2>{e(t["revTitle"])}</h2>\n  <div class="g3">\n{out["reviewsHtml"]}\n  </div>\n</div>\n</section>'
        if SHOW_REVIEWS else "<!-- Parent reviews section: hidden until real reviews are added (SHOW_REVIEWS in tools/build_site.py) -->")
    return out


def build(t, dest):
    tpl = Template((ROOT / "tools" / "site_template.html").read_text(encoding="utf-8"))
    vals = {k: escape(v) for k, v in t.items() if isinstance(v, str)}
    vals.update(lists(t))
    html = tpl.substitute(vals)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print("wrote", dest.relative_to(ROOT))


if __name__ == "__main__":
    build(EN, ROOT / "index.html")
    build(RU, ROOT / "ru" / "index.html")
