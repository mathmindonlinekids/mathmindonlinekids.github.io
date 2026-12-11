// MathMind Online — showcase site: state map picker and the free-diagnostic request form.
(function () {
  var RU = document.documentElement.lang === 'ru';
  var pick = function (r) { return RU ? r[2] : r[1]; };

  // Example maps. Skill names follow the platform's skill catalog (supabase/migrations/*_skills.sql in mathmind-platform).
  // Status: m = mastered, p = working on it, n = next up. The statuses are an example, not a real student.
  var MAPS = {
    NC: { std: 'NC Standard Course of Study, Grade 3', state: [
      ['m', 'Meaning of multiplication', 'Смысл умножения', 'Puzzle Peaks'],
      ['p', 'Multiplication facts within 100', 'Таблица умножения до 100', 'Puzzle Peaks'],
      ['p', 'Two-step word problems', 'Задачи в два действия', 'Puzzle Peaks'],
      ['m', 'Time to the minute, elapsed time', 'Время до минуты', 'Measure Mountains'],
      ['n', 'Fractions on a number line', 'Дроби на числовой прямой', 'Fraction Forest'],
      ['n', 'Equivalent fractions', 'Равные дроби', 'Fraction Forest'],
      ['n', 'Area and multiplication', 'Площадь и умножение', 'Shape City'] ] },
    FL: { std: 'Florida B.E.S.T., Grade 4', state: [
      ['m', 'Place value up to 1,000,000', 'Разряды до миллиона', 'Big Numbers Bay'],
      ['p', 'Multiply 2-digit by 2-digit', 'Умножение двузначных чисел', 'Big Numbers Bay'],
      ['p', 'Divide by a 1-digit number, remainders', 'Деление на однозначное, остаток', 'Big Numbers Bay'],
      ['m', 'Equivalent fractions', 'Равные дроби', 'Fraction Forest'],
      ['n', 'Add and subtract fractions', 'Сложение и вычитание дробей', 'Fraction Forest'],
      ['n', 'Angles: types and measure', 'Углы: виды и величина', 'Shape City'],
      ['m', 'Perimeter and area of rectangles', 'Периметр и площадь', 'Shape City'] ] }
  };
  var CORE = [
    ['m', 'Mental math: smart order', 'Устный счёт: удобный порядок'],
    ['p', 'Bar models for word problems', 'Схемы-отрезки для задач'],
    ['n', 'Equations', 'Уравнения'],
    ['n', 'Divisibility rules', 'Признаки делимости'] ];
  var OLY = [
    ['p', 'Working backwards', 'Решение с конца'],
    ['n', 'Logic puzzles, truth and lies', 'Логические задачи'],
    ['n', 'Counting and combinations', 'Подсчёт вариантов'] ];

  function li(r, withLand) {
    var el = document.createElement('li');
    var d = document.createElement('span'); d.className = 'dot ' + r[0]; d.setAttribute('aria-hidden', 'true');
    var n = document.createElement('span'); n.className = 'name'; n.textContent = pick(r);
    el.appendChild(d); el.appendChild(n);
    if (withLand) { var l = document.createElement('span'); l.className = 'land'; l.textContent = r[3]; el.appendChild(l); }
    return el;
  }
  function fill(id, rows, withLand) {
    var ul = document.getElementById(id); if (!ul) return;
    ul.textContent = '';
    rows.forEach(function (r) { ul.appendChild(li(r, withLand)); });
  }
  function show(st) {
    document.querySelectorAll('.pick').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.state === st)); });
    var m = MAPS[st];
    document.getElementById('map-cols').hidden = !m;
    document.getElementById('map-other').hidden = !!m;
    if (!m) return;
    document.getElementById('map-std').textContent = m.std;
    fill('map-state', m.state, true);
    fill('map-core', CORE);
    fill('map-oly', OLY);
  }
  document.querySelectorAll('.pick').forEach(function (b) {
    b.addEventListener('click', function () { show(b.dataset.state); });
  });
  if (document.getElementById('map-cols')) show('NC');

  // Request form → Google Sheet (Apps Script web app from config.js, sheet "Leads").
  var form = document.getElementById('book-form');
  if (!form) return;
  var URL_ = (window.MATHMIND || {}).SCRIPT_URL || '';
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = document.getElementById('book-err');
    err.hidden = true;
    var fd = new FormData(form);
    if (fd.get('website')) return; // spam bot filled the hidden field
    var lead = { type: 'lead', lang: RU ? 'ru' : 'en', page: location.pathname, ts: new Date().toISOString() };
    ['parent', 'email', 'phone', 'grade', 'state', 'tz', 'goal'].forEach(function (k) { lead[k] = String(fd.get(k) || '').slice(0, 200); });
    var btn = form.querySelector('button[type=submit]');
    btn.disabled = true;
    var done = function () {
      form.hidden = true;
      document.getElementById('book-thanks').hidden = false;
    };
    if (!URL_) { err.hidden = false; btn.disabled = false; return; }
    fetch(URL_, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(lead) })
      .then(done)
      .catch(function () { err.hidden = false; btn.disabled = false; });
  });
})();
