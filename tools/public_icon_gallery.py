"""Export browser-only gallery pages, two locales and one set of cooked pictures.
[TESTED: 2026-12-25, Chrome, testcases/reports/2026-12-25_komp050_icon_review.md] Run after icon_review.py, no personal decisions or game installation are read.
"""
from pathlib import Path
import base64
import hashlib
import json
import re
import sys

from icon_review import PAGE, WORK, dump

RU = {
    "Открыта отдельная копия. Решения сохраняются в этом браузере. Скачайте их, чтобы передать в проект.":
    "Отметки и комментарии остаются в вашем браузере. Вы можете скачать их в виде файла.",
    "Загружаю решения…": "Загружаю значки…",
}

EN = {
    'Значки инвентаря': 'Inventory icons', 'Просмотрено': 'Reviewed',
    'Скачать файл с решениями и комментариями': 'Download your choices and comments',
    'Загружаю значки…': 'Loading icons…', 'Разделы инвентаря': 'Inventory categories',
    'Нажмите на рисунок, чтобы рассмотреть его крупнее. Повторное нажатие на выбранную кнопку снимает отметку.':
    'Select an icon to enlarge it. Select the same choice again to clear it.',
    'Найти предмет или номер': 'Search items or numbers', 'Поиск по названию или номеру': 'Search by name or number',
    'Раздел инвентаря': 'Inventory category', 'Размер рисунка': 'Icon size',
    'Число значков на странице': 'Icons per page', 'По 48': '48 per page', 'По 96': '96 per page', 'Все сразу': 'Show all',
    'В этой выборке нет значков': 'No matching icons', 'Попробуйте другое название или снимите фильтры.':
    'Try another name or clear the filters.', 'Показать все значки': 'Show all icons', 'Крупный план': 'Full view',
    'Все значки': 'All icons', 'Оружие': 'Weapons', 'Луки и стрелы': 'Bows and arrows', 'Доспехи': 'Armor',
    'Щиты': 'Shields', 'Одежда': 'Clothing', 'Кольца': 'Rings', 'Амулеты': 'Amulets', 'Камни': 'Gems',
    'Ингредиенты': 'Ingredients', 'Алхимия': 'Alchemy', 'Книги и свитки': 'Books and scrolls', 'Ключи': 'Keys',
    'Разное': 'Miscellaneous', 'Без решения': 'Undecided', 'Принято': 'Accept', 'Заменить': 'Replace',
    'С комментарием': 'With comments', "'Все'": "'All'", 'Сохранено в браузере': 'Saved in this browser',
    'Скачайте решения': 'Download your choices', 'Скачать решения': 'Download choices', 'Отменить': 'Undo',
    'Сведения о значке': 'Icon details', 'Рисунок есть в архиве, но в перечне вещей он не встретился.':
    'This icon is in the archive but no item in the current inventory list uses it.',
    'Увеличить': 'Enlarge', 'Комментарий': 'Comment', 'предыдущий': 'previous',
    'Предыдущая страница': 'Previous page', 'Следующая страница': 'Next page',
    'Страница': 'Page', 'Отметка снята': 'Choice cleared', 'Предыдущий': 'Previous',
    'Следующий': 'Next', 'Закрыть': 'Close', 'Ширина значка': 'Icon width', ' пикселей': ' pixels',
    'Отметки и комментарии остаются в вашем браузере. Вы можете скачать их в виде файла.':
    'Your choices and comments stay in this browser. Download a copy to keep them.',
    'Хранилище браузера недоступно. Скачайте решения перед закрытием.':
    'Browser storage is unavailable. Download your choices before closing.',
    ' из ': ' of ', 'ru-RU': 'en-US', 'lang="ru"': 'lang="en"',
    "all:'All',todo:'Undecided',yes:'Accept',no:'Replace'": "all:'All',todo:'Undecided',yes:'Accepted',no:'Replace'",
    'Женский вариант':'Female variant', 'Мужской вариант':'Male variant', 'Запасной значок':'Spare icon',
    'Тяжёлые доспехи':'Heavy armor','Лёгкие доспехи':'Light armor',
}
SPARE = {"t_curiass": "Imperial Palace Cuirass", "t_boots": "Imperial Watch Boots",
         "t_cuirass": "Imperial Watch Cuirass", "t_gauntlets": "Imperial Watch Gauntlets",
         "t_greaves": "Imperial Watch Greaves"}


def static_template():
    """Strip the complete project write path. Fail if a new network call appears."""
    t = Path(__file__).with_name("icon_review.html").read_text("utf8")
    t = t.replace("online=location.protocol!=='file:'","online=false")
    t = t[:t.index("function saving()")] + """
function saving(){
 $('saved').textContent=localOK?'Сохранено в браузере':'Скачайте решения';
 $('notice').hidden=false;
 $('notice').textContent=localOK?'Отметки и комментарии остаются в вашем браузере. Вы можете скачать их в виде файла.':'Хранилище браузера недоступно. Скачайте решения перед закрытием.'
}
function edit(i,values){
 const value={...get(i),...values,sha:i.sha,at:new Date().toISOString()};
 state[i.key]=value;write('edit/'+i.key,value);saving()
}
function restore(){
 for(const i of items){
  const draft=read('edit/'+i.key,null);
  if(draft?.sha===i.sha)state[i.key]=draft
 }
 ready=true;saving();render();
 requestAnimationFrame(()=>scrollTo(0,prefs.y||0))
}
""" + t[t.index("function notify("):]
    t = t.replace("if(!large)t.rows=1;flush()", "if(!large)t.rows=1")
    t = t[:t.index("window.addEventListener('pagehide'")] + "window.addEventListener('pagehide',remember);\n" + t[t.index("if('scrollRestoration'"):]
    t = t.replace("img.src='data:image/webp;base64,'+i.image", "img.src=i.image")
    t = t.replace('<div class="over">Krinik Oblivion · 0.5.0</div>',
                  '<div class="over">Krinik Oblivion · 0.5.0 &nbsp; <a style="color:inherit" href="index.html" lang="ru">RU</a> / <a style="color:inherit" href="en.html" lang="en">EN</a></div>')
    for old,new in RU.items():
        t=t.replace(old,new)
    if any(key in t for key in ['fetch(', '127.0.0.1', '/decision', 'XMLHttpRequest', 'WebSocket', 'pending.set(', 'flush(']):
        raise ValueError('Public build still includes a network save path')
    return t


def build(dest, page=PAGE):
    text = page.read_text('utf8')
    data = json.loads(text.split('<script id="data" type="application/json">')[1].split('</script>')[0])
    eng = json.loads((WORK/'en.json').read_text('utf8'))
    rus = json.loads((WORK/'ru.json').read_text('utf8'))
    folder = dest/'icons'
    images = folder/'img'
    images.mkdir(exist_ok=True,parents=True)
    identity = hashlib.sha256(dump([(i["key"],i["sha"]) for i in data]).encode()).hexdigest()
    for i in data:
        if set(i) != {'key','sha','size','title','group','part','names','refs','image','n'}:
            raise ValueError('Unexpected metadata, review the export')
        payload = base64.b64decode(i['image'],validate=True)
        if payload[8:12]!=b'WEBP':
            raise ValueError('Unexpected asset')
        file=images/(hashlib.sha256(payload).hexdigest()+'.webp')
        if not file.exists() or file.read_bytes()!=payload:
            file.write_bytes(payload)
        i['image']=file.relative_to(folder).as_posix()
    template=static_template().replace('__CATALOG__',identity)
    (folder/'index.html').write_text(template.replace('__ITEMS__',dump(data)),'utf8',newline='\n')
    for item in data:
        keys=[ref.casefold() for ref in item["refs"] if eng.get(ref.casefold())]
        keys.sort(key=lambda k:rus.get(k,"").strip()!=item["title"])
        item['names']=list(dict.fromkeys(eng[k].strip() for k in keys))
        if keys:
            item['title']=item['names'][0]
        else:
            item['title']=SPARE[Path(item['key']).stem]
        if item['key'].endswith('/t_icongold.uasset'):
            item['title']='Gold Coin'
        if item['part']:
            item['part']=EN[item['part']]
    for old,new in sorted(EN.items(),key=lambda entry:-len(entry[0])):
        template=template.replace(old,new)
    template=template.replace("all:'All',todo:'Undecided',yes:'Accept',no:'Replace'", "all:'All',todo:'Undecided',yes:'Accepted',no:'Replace'")
    if re.search('[а-яА-Я]',template.replace("replace(/ё/g,'е')","")):
        print([s[:130] for s in template.splitlines() if re.search('[а-яА-Я]',s)])
        raise ValueError("Check English template")
    (folder/'en.html').write_text(template.replace('__ITEMS__',dump(data)), 'utf8',newline='\n')
    (dest/'.nojekyll').write_text('','utf8')
    (dest/'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=icons/"><title>Krinik Oblivion</title><a href="icons/">Krinik Oblivion · Inventory icons</a></html>','utf8')
    print(len(data),'records',len(set(i['image'] for i in data)),'images',identity[:12])


if __name__ == '__main__':
    build(*map(Path,sys.argv[1:]))
