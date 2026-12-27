"""Rebuild the phone audit from the three guide snapshots and the audit ledger."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / 'researches/oblivion/mod_audit'
IDEAS = ROOT / 'ideas/oblivion'
REPORTS = {
    'quality_p/review_060': 'Мир и дома в 0.6.0',
    'quality_m/review_051': 'Проверка 0.5.1',
    'people21/people21_syncmap': 'Модели персонажей',
    'wild21/audit_old_mods': 'Старые моды',
    'life21/audit_treasure': 'Добыча и цены',
    'combat23/audit_balance': 'Баланс боя',
    'quality_p/review_combat_quality_p_2': 'Боевые навыки',
    'quality_p/review_060_quality_p_2': 'Повторная проверка 0.6.0',
}
SECTIONS = dict(zip(['Skills and gathering','Fixes and mod support','World visuals',
    'Interface and camera','Light and weather','Maps and travel','Combat and equipment',
    'Characters and armor','Russian language','Adventures'],
    ['Навыки и сбор ресурсов','Исправления и поддержка модов','Облик мира',
    'Интерфейс и камера','Свет и погода','Карты и путешествия','Бой и снаряжение',
    'Персонажи и доспехи','Русский язык','Приключения'], strict=True))


def read(path):
    return path.read_text(encoding='utf-8-sig')


def archive():
    ARCHIVE.mkdir(exist_ok=True, parents=True)
    for key in REPORTS:
        src = ROOT / '.work/team21' / (key + '.md')
        if not src.is_file():
            continue
        body = re.sub(r'(?i)(?:[a-z]:[/\\]users|/home|/users)[/\\][^/\\\s]+', '~', read(src))
        body = re.sub(r'(?i)(?:github_pat_|gh[pousr]_|sk-)[\w-]{15,}|[\w.+-]+@[\w.-]+\.\w+', '[redacted]', body)
        body = re.sub(r'(?i)(\b(?:api[_-]?key|token|password|authorization)\s*[:=]\s*).*', r'\1[redacted]', body)
        (ARCHIVE / src.name).write_text(body, encoding='utf8')
    return {p.relative_to(ROOT).as_posix(): title for k,title in REPORTS.items()
            if (p := ARCHIVE / (Path(k).name+'.md')).exists()}


# Bind each reviewed combination to its participants. The first is the place to
# ask the question, so that one concern never becomes four owner decisions.
BALANCE = """
Better Enchanting|1500 smartsoulgems fourrings|Великая душа даёт +61 к характеристике вместо +10. Если эффекты сложатся, четыре кольца дадут до +244.
Improved Alchemy|4470 1500 heroleveling|При алхимии 100 зелье может стать в 3,72 раза сильнее и действовать почти вдвое дольше.
HeroLeveling,|heroleveling|При навыке 100 из одной порции трав выходит в среднем {yield100} бутылки.
KrinikOblivionMagicAltars|magicaltars smartsoulgems 1500|При интеллекте 50 работа стоит 1010 монет, при 100 всего 10.|Должны ли вещи, которые временно повышают интеллект, так сильно снижать цену у алтаря?
Mages Guild Infinitum +|3734 2323|За три одинаковые эссенции герой навсегда повышает характеристику на единицу.|Как часто разрешать обмен эссенций на постоянную прибавку?
Respawning Varla|1895 281|Камни можно забрать снова. Камень Варла стоит 1000 монет, Велкинд стоит 60.
Double Weapon|256 4452|Оружие вмещает вдвое больше заряда и бесплатно восстанавливает 400 единиц в сутки.
Auto Upgrade|567 256|Клинок, полученный на первом уровне, может повысить базовый урон с 7 до 21.
Valuable Clutter|281 2967 2716|Общая цена 152 предметов одежды выросла с 2078 до 7949 монет.
Robe Unlocker|836 fourrings|У 67 из 71 проверенной вещи изменилось то, что можно надеть вместе с ней.
Simple Uncapped Skills|2445 1846|При навыке 200 множитель урона оружия вырос с 1,7 до 3,2.
Simple Uncapped Attributes|2323 2068|При характеристике 200 множитель урона оружия вырос с 1,25 до 1,75.
Combat +|combat stealth 1846 2068|При скрытности 100 выстрел из укрытия наносит тройной урон. Попадание в голову удваивает его ещё раз.|Должен ли скрытный выстрел в голову наносить шестикратный урон?
DifficultySettings|difficultysettings slowmotion|Каждые 50 делений сложности удваивают урон или уменьшают его вдвое.
Skills XP|1414|На высоких уровнях навыка для следующего очка нужно заметно больше опыта.
ArmorSkills|4045 2776 2770|За блок и скрытность герой получает вдвое больше опыта.
Shade|3472 5759|Снаряжение изнашивается в пять раз медленнее. Ремонт даёт в пять раз больше опыта.|Сколько опыта должен приносить мелкий ремонт?
Magic Skill|3965|Промах тоже приносит опыт. Стоит проверить несколько промахов подряд.
Blessings Rework|4428|Айлейдский колодец даёт 100 единиц магии на полчаса вместо 50 на пять минут.
Alchemy Overhaul|496|Обычное лечебное зелье возвращает 35 единиц здоровья за пять секунд.
Responsive Combat|2792 1536|Вместо десяти врагов на героя могут напасть сразу восемьдесят.
Dungeon Detection|2195 4433 321|Расстояние, на котором враги поднимают тревогу, сократилось в четыре раза.|На каком расстоянии в городе должны услышать тревогу?
CampFireDmg|1701 5891|Костёр наносит в сумме 64 единицы урона вместо 16.
UORP,|477|Урон меча Агамира снизился с 11 до 8.
Mages Guild Radiant|3858|За мага платят до 1500 монет. В другой ветке задания растёт навык.|Стоит ли давать опыт сверх платы за задание гильдии магов?
Fighters Guild|3264|За повторное задание на 50 уровне платят 800 или 1600 монет.|Сколько должна платить гильдия бойцов за самую дорогую охоту?
Arena Infinitum|3371|На 50 уровне за победу над тремя соперниками платят 1200 монет.
County Bounties|5724|На 50 уровне награда за некоторые задания достигает 1000 монет.
Simple Bounty|5519|За каждый принесённый палец платят 100 монет.
Dark Brotherhood|3170|Повторные контракты приносят до 800 монет.
Thieves Guild|3529 732|К концу сюжета нужно сбыть краденого на 5000 монет вместо 1000.
KOTN|5470 5478|За задание дают до 500 монет. Двойную выплату не подтвердили.
Mages Guild Infinitum|3734|Награда за эликсир растёт с 50 до 750 монет.
Little Locations|2225|Герой может получить до 1000 монет, пять единиц удачи или две единицы интеллекта.|Оставить ли постоянные прибавки за находки?
Leveled Creature|221|Даже на 50 уровне герою могут встретиться существа первого уровня.
Respawning Nirnroot|2488 2485|После обновления местности корень Нирна можно собрать снова.
ReAjusted|5842 smartsoulgems|В мире появляются 13 новых посохов.
Unlimited Shop|3200|Каждые 500 монет вложений повышают торговый лимит на 500, а отношение торговца на 10.
Adjusted Timescale|258 1659|Игровые сутки без ожидания длятся 144 минуты вместо 48.
Better Cyrodiil|1496 259 2471|Поездка по новому маршруту стоит от 50 до 170 монет.
KrinikOblivionArrows|tweaks|Выпущенные стрелы можно искать до десяти минут. Дополнительных стрел мод не выдаёт.
"""


def balance(mods, path):
    lookup = {str(m.get('nexus') or k.removeprefix('krinikoblivion')):m for k,m in mods.items()}
    report=read(ROOT/path)
    for line in report.splitlines():
        if not line.startswith('| ') or '**' not in line or line.count('|')!=5:
            continue
        name, numbers, details, advice = map(str.strip,line.strip('|').split('|'))
        for spec in BALANCE.strip().splitlines():
            prefix, ids, finding, *question = spec.split('|')
            if not name.startswith(prefix):
                continue
            if prefix=='KrinikOblivionMagicAltars' and '| 50 | 6 100 | 800, +31 | 3 100 | 889 |' in report:
                finding='При интеллекте 50 зачарование стоит 6100 монет. По расчёту, если надеть кольцо на +31 к интеллекту, следующее такое же зачарование обойдётся в 889 монет. В игре это ещё не проверили.'
            if '{yield100}' in finding:
                match=re.search(r'25 / 50 / 100 / 200 равно [\d,]+ / [\d,]+ / ([\d,]+)',numbers)
                finding=finding.format(yield100=match[1]) if match else ''
            for i, key in enumerate(ids.split()):
                row = lookup[key]
                if path not in row['links']:
                    row['links'].append(path)
                row.setdefault('balance',[]).append(dict(group=name,found=finding,
                    advice=advice.replace('**','')))
                if not i and question and 'Спросить Николая' in advice:
                    row.update(wait=True,question=question[0])
            break
# Short Russian readings of the evidence column, keyed by guide id.
SEEN = {
    '13':'Здоровье, магия и запас сил видны в левом нижнем углу при разрешении 4К.',
    '177':'Края экрана остаются светлыми при скрытном движении и с половиной здоровья.',
    '222':'У текста есть обводка, фон исчез.',
    '1814':'На ближнем и дальнем плане герой остаётся в центре.',
    '5803':'На один кадр уходит 25 микросекунд.',
    '1064':'Оружие в руке, стрелы и доспехи подсвечены фиолетовым.',
    '473':'Текст меняется один раз при запуске.',
    'krinikobliviondialoguenames':'Имя видно прямо на изображении без подложки.',
    '4994':'Значок соответствует действующему эффекту.',
    '2440':'Игра показывает вопрос о подтверждении.',
    '479':'На карте появились все 35 колодцев и 24 камня.',
    '3404':'У каждой метки есть своё название.',
    '3915':'Все 59 названий отображаются по-русски.',
    '153':'Лошадь откликается на свист.',
    '219':'Во всех 105 приказах спутникам включён бег.',
    '258':'Время в игре идёт в 9,9 раза быстрее реального.',
    '5886':'Проверили несколько заданий, названия, клавиши и стоимость.',
    'white-ayleid-ruins-8k-variant':'Вильверин сложен из белого камня.',
    'greener-grass':'Игра использует текстуры мода.',
    '855':'Руины видны в поле.',
    '5532':'За стеклом виден камень.',
    '5577':'Перегонный куб выглядит стеклянным.',
    '5262':'На улице нет травы.',
    '5732':'Днём свет тёплый, в полночь голубой.',
    '5229':'В полночь листья светятся.',
    '5213':'В форте Эш в корзине горят поленья.',
    '4400':'Проверили все шесть спусков и подъёмов.',
    '164':'При разрешении 4К виден светлый ромб шириной десять пикселей.',
    '1228':'Блок прерывает удар во время замаха.',
    '321':'Вероятность выронить оружие равна нулю.',
    '1536':'В игре совпали все восемь проверенных настроек.',
    '5759':'Под действием щита доспехи по-прежнему изнашиваются.',
    '2776':'За отражённый удар герой получает 3 очка опыта вместо 1,5.',
    '4045':'За удар по лёгкой броне герой получает 3 очка опыта, по тяжёлой 2,5.',
    '2485':'У 19 мест добычи включено обновление запасов.',
    'valuable-clutter':'В игре сверили 226 цен.',
    '1433':'Ткань целая и спереди, и сзади.',
    '5850':'Цепи в камере целые, на них видна ржавчина.',
    '1614':'На коже не видно шва.',
    '609':'Весь комплект и щит выглядят тёмными.',
    'garikgrea_voices':'Прослушали вступительную сцену целиком.',
    '5709':'В одном сравнении частота выросла с 37,8 до 40,2 кадра в секунду.',
    '282':'Загрузились все 18 дополнений.',
    '32':'Запустился 21 сценарий.',
    '1966':'Игра берёт названия для карты из файлов мода.',
    '5891':'Газ наносит урон только вблизи ловушки.',
    '4978':'Один камень появился в трёх строках.',
    '18':'После попадания из посоха отметка не появилась.',
    '256':'В игре проверили заряд у 998 предметов. В одном из примеров заряд вырос с 9000 до 18000.',
    'leveled-creature-and-item-diversity':'В игре подтвердились обе настройки разнообразия.',
    '2195':'Дальность тревоги в игре сократилась в четыре раза.',
    '1414':'В игре сверили оба параметра роста навыка.',
    '2770':'За скрытность герой получает 1 очко опыта вместо 0,5 и 4 вместо 2.',
    'improved-alchemy-4x-variant':'В игре сверили все четыре настройки алхимии.',
    '496':'Проверили 125 ингредиентов и 25 зелий. Вместо 15 единиц сразу герой получает по три в секунду пять секунд подряд.',
    'better-enchanting-and-soul-gems':'В игре сверили все девять настроек зачарования.',
    'shade-s-repair-and-armorer-tweaks-5x-variant':'В игре сверили все три настройки ремонта.',
    '3233':'На имперце осмотрели комплект с двух сторон. Видна фактура металла, швов нет.',
    '4567':'Комплект осмотрели с двух сторон. Хорошо видна кожа, швов нет.',
    '3395':'Золото блестит на обращённых к небу частях доспехов.',
    'segnetofaza_ru':'Тексты перевода видны на всех снимках проверки.',
    '477':'В запущенной игре сохранились 1156 изменений патча.',
    '4475':'Библиотека нужна загрузчику Mainspring и четырём модам. Два файла из трёх относятся к другим версиям игры.',
}
REPAIRS = {
    'krinikoblivionmanager':'Менеджер больше не запускает второй поток.',
    '5804':'Дополнительные часы теперь выключены по умолчанию.',
    'krinikoblivioncharactersaver':'После отмены экспорта лишний снимок не остаётся.',
    '1201':'После смерти с открытым колесом время больше не остаётся замедленным.',
    '1843':'Вернули золотистую карту с русскими названиями.',
    '1119':'Карта работает без второго потока.',
    '3155':'В сборку вернули недостающие тексты.',
    '4277':'Текст о сумке теперь можно дочитать по-русски.',
    '5805':'Исправили лишний обход объектов игры.',
    '5801':'Герой опускает лук без потери стрелы, даже последней.',
    '2445':'У мастера удалось поднять навык со 110 до 111.',
    '5842':'Посохи теперь добавляет один мод.',
    '5799':'Исправили меню модов. Закрытое меню зря перебирало объекты игры.',
}
OPEN = {
    '141':'Нужно увидеть, какие сообщения появляются в углу экрана.',
    '1659':'Нужно замерить скорость ожидания.',
    '3689':'Нужно увидеть, зажигают ли путники свои факелы.',
    '4433':'Нужно увидеть, как стражник останавливает бой.',
    '1846':'Нужно отдельно измерить урон при навыке выше 100.',
    '2068':'Нужно отдельно измерить урон при характеристике выше 100.',
    '3965':'Нужно проверить, сколько опыта дают повторные промахи.',
    **dict.fromkeys('5720 5728 5689 4957 5874'.split(),'Николаю осталось послушать звук в игре.'),
}
CHECKS = [
    ('krinikobliviondeletespells','review_051','Закрытие вопроса могло подтвердить удаление заклинания. При смене строки можно было удалить другое заклинание.','Меню требует явного согласия и проверяет выбранное заклинание повторно.','Проверить отмену и повторный выбор на пробном сохранении.'),
    ('2973','review_060','Гоблины могли отнести тотем не в тот лагерь.','Исправили выбор родного лагеря.','Проследить за кражей и возвращением тотема.'),
    ('4497','review_060','В доме могли пропасть вещи после обновления сундука. Ключ от корабля встречался сразу в нескольких бочках.','Для домашних вещей выделили отдельные хранилища и убрали лишние ключи.','Проверить сохранность вещей и пополнение товара у торговца.'),
    ('1797','review_060','Если отключить мод, в сохранении останутся ссылки на дом и хранилище.',None,'Проверить переход на прежнее сохранение.'),
    ('4028','review_060_quality_p_2','Из-за призраков часть оружия могла не встретиться на низких уровнях.','Повторная проверка файлов подтвердила доступность всех десяти вариантов с первого уровня.','Проверить новую сборку в игре.'),
    ('2207','review_060_quality_p_2','Мод отменял часть исправлений поведения существ.','В файлах восстановили принадлежность сприггана к группе.','Проверить поведение самки оленя.'),
    ('836','people21_syncmap','У некоторых персонажей брюки проступают сквозь пояс мантии.',None,'Проверить модели пяти мантий.'),
    ('1895','people21_syncmap',None,None,'В Анютвиле проверить, что герой получает ровно один камень и тот появляется снова.'),
    ('3200','people21_syncmap',None,None,'Проверить инвентарь торговца после вложения 500 монет.'),
    ('2225','people21_syncmap',None,None,'Проверить свёрнутую страницу, подсказки и награду в сундуке.'),
    ('krinikoblivioncombat','review_combat_quality_p_2',None,None,'Сверить урон оружия в игре с расчётом.'),
    ('krinikoblivionstealth','review_combat_quality_p_2',None,None,'Проверить урон скрытного выстрела в голову.'),
]
WITHOUT = {
    '3264':'Исчезнут дополнительные контракты на охоту за чудовищами и даэдра.',
    '3734':'Гильдия перестанет выдавать новые поручения на изучение зверей, изготовление посохов и доставку эликсиров.',
    '3858':'Исчезнут дополнительные походы за реликвиями и некромантами.',
    '2225':'Из мира пропадут добавленные места вместе с их находками.',
    'krinikoblivioncombat':'Попадание в голову больше не даст двойной урон от этого мода.',
    '2195':'Шум боя снова привлечёт врагов с 57 метров вместо 14.',
    'krinikoblivionmagicaltars':'Алтари перестанут снижать цену работы за высокий интеллект.',
    'shade-s-repair-and-armorer-tweaks-5x-variant':'Снаряжение будет изнашиваться в пять раз быстрее, а ремонт принесёт в пять раз меньше опыта.',
}

# The combined patch and stock game have no guide rows of their own.
FAULTS = """
022E92|477|Первое возвращение в Гильдию магов|Игра может неверно списать пыль вампира и прервать задание.|Исправить подсчёт и проверить обычную пыль и пыль для задания.
025032|477|Второе возвращение в Гильдию магов|Герой рискует не восстановить членство.|После исправления сверить ранг героя и содержимое его сумки.
007977|141|Слуга в логове|Если герой сразу уйдёт, слуга может не вернуться вовремя.|Исправить отсчёт дней и проверить оба варианта награды.
014E53||Разговор с Илавом в Deluxe|Разговор может начаться до окончания заклинания. Ошибка есть в самой игре.|Исправить отсчёт времени в дополнении к сборке.
04E9A0|141|Вороная лошадь из Чейдинхола|При смене брони игра может счесть лошадь погибшей и снова выставить её на продажу.|Сохранить исправление из неофициального патча и поменять только текст уведомления.
03DB3C|141|Кормление вампира|После кормления вампиризм может усилиться раньше времени.|Восстановить отсчёт времени и проверить кормление около полуночи.
11 NPC_||Персонажи заданий|Пока неизвестно, сохранят ли 11 персонажей своё состояние после ухода героя.|Сравнить поведение до исправления и после него.
00396D||Бритва Мерунеса|Невидимая преграда может помешать пройти. Расхождение есть и в самой игре.|Сначала пройти это место и проверить, срабатывает ли событие.
12 стражников||Снаряжение стражников|При обыске у двенадцати стражников можно найти лишний комплект одежды.|Оставить по одному предмету из каждого списка.
0034DD||Стрелы Базурга|При обновлении снаряжения у него может измениться запас стрел.|Исправить количество и проверить запас после боя.
005519|836|Значки мантий|Пять мантий могут выглядеть одинаково в сумке.|Вернуть значки из неофициального патча и сохранить возможность носить другие вещи под мантией.
044C45|836 2967|Мантия с другими вещами|Нужно проверить, какие части тела скрывает одежда.|Сравнить оба варианта в игре, сохранив свободные места для вещей.
00CCBA|141|Статуя дракона|Первое обращение к статуе может дать другой результат.|Дважды обратиться к статуе в один день.
LittleLocationsRU|4277|Смена языка|После смены языка могут иначе работать сундуки.|Открыть сундуки на старом сохранении после смены языка.
"""


def faults(mods,path):
    body=read(ROOT/path)
    extra=[]
    for spec in FAULTS.strip().splitlines():
        anchor,keys,place,found,advice=spec.split('|')
        if anchor not in body:
            continue
        issue=dict(place=place,found=found,advice=advice)
        if not keys:
            extra.append(issue)
        for key in keys.split():
            row=mods[key]
            row.setdefault('risks',[]).append(issue)
            row['broken']=True
            if path not in row['links']:
                row['links'].append(path)
    return extra


def owner_history(card):
    history=[]
    for line in read(card).splitlines():
        if '[OWNER]' not in line:
            continue
        part=line.split('[OWNER]',1)[1].split('[AI]',1)[0]
        date=re.search(r'(\d+) December 2026 (\d\d:\d\d)',part)
        quotes=re.findall('«[^»]+»',part)
        if date and date[1]!='23' and quotes and not any('Nexus' in q for q in quotes):
            history.append(f'{date[1]} декабря 2026 года, {date[2]}. '+ ' '.join(quotes))
    return history
# The room index also counts quest-only and inaccessible stock. Keep it
# separate from the author's shortlist of actual decisions.
TREASURE = """
434 170|3734|Библиотека Гильдии магов в Корроле|30 заготовок посохов стоят 90 000 монет. Они лежат в запертом сундуке торговца. Бесплатно их не раздают.
2664 2329||Тестовые комнаты|Кошелёк на 65 535 монет есть в самой игре. Доступного магазина с такой суммой не нашли.
−301 −313|3529|Дом Карандиала в Бравиле|Цель кражи стоит 30 000 монет. Она появляется по заданию. Возможность продать её не подтверждена.
4 117 −104|3529|Брума и часовня Бравила|Два предмета по 25 000 монет появляются только по заданию. Возможность продать их не подтверждена.
85318 46766|2225|Сиродил, орочья кираса и камень Варла|Рядом лежат кираса за 940 и камень за 1000 монет. В отчёте предлагают убрать оба предмета.
816 84|3734|Гильдия магов в Лейавине|Двенадцать книг по 5000 монет нужны для обучения. Если убрать их, обучение перестанет работать.
3904 −192|1895|Макаментейн|Четыре камня Варла стоят по 1000 монет. Их можно собирать повторно. Время до следующего сбора в игре ещё не проверили.
−4282 2099|3858|Эленглинн и другие подземелья|В заданиях участвуют 39 магических камней по 1000 монет. Доступ к ним до задания не подтверждён.
103228 −162831|2225|Сиродил, три пустых камня душ|Чёрный, большой и великий камни вместе стоят 800 монет. Отчёт предлагает убрать чёрный и великий. Большой обсуждается отдельно.
95262 −166954|2225|Затонувший корабль|Дневник под водой стоит 750 монет. Можно сохранить рассказ и снизить цену.
784 463|4400|Подвал в Лейавине|Два сильных зелья стоят 583 монеты. Доступ зависит от владения домом.
15044 46038|3529|Набережная|В ящике числятся 500 монет. Через него сдают украденную вещь. Доступ к деньгам не подтвердили.
26244 149812|2727|Брума, камень на украшении|Велкиндский камень стоит 60 монет. Нужно проверить, можно ли его взять.
"""
ROOM_MODS = {
    'ThievesGuildInfinitum':'3529','CountyBounties':'5724','MagesGuildRadiantNecroQuests':'3858',
    'KnightsOfNineRadiantDungeonQuests':'5478','LittleLocations':'2225',
    'RespawningVarlaAndWelkyndStones':'1895','Unofficial Oblivion Remastered Patch':'477',
    'quaintwayshrines':'3967','MagesGuildInfinitum':'3734','quaintinns':'4171',
    'RealLightsImperialCity':'2852','FightersGuildInfinitum':'3264','ClutteredBruma':'2727',
    'HouseBasements':'4400','RRL - Skingrad':'rabbit-s-real-lights-skingrad',
    'Lanterns of Cyrodiil':'3433','RRL - Bruma':'4460','RRL - WestWealdInn':'rabbit-s-real-lights-west-weald-inn',
    'RRL - Cheydinhal':'4197','RRL - Wawnet Inn':'rabbit-s-real-lights-wawnet-inn',
    'ArenaInfinitum':'3371','DarkBrotherhoodInfinitum':'3170',
    'Frostcrag Spire home access only after mages guild questline':'2471','Lumiere':'3100',
}


ITEMS = {
    'BlackSoulGem':'Чёрный камень душ','EbonyHelmet':'Эбонитовый шлем',
    'EncArrow3':'Серебряные огненные стрелы','EncArrow4':'Двемерские стрелы безмолвия',
    'EncArrow5':'Эльфийские ледяные стрелы','EnchDwarven':'Двемерский огненный меч',
    'EnchOrcish':'Орочий щит','FurHelmet':'Меховой шлем','Gem0Gold':'Золотой самородок',
    'Gem0Silver':'Серебряный самородок','Gem3':'Рубин','Gem4':'Сапфир','Gem5':'Изумруд',
    'Gem6':'Алмаз','JewelryRing3':'Кольцо с рубином','JewelryRing4':'Кольцо с сапфиром',
    'LLAmelionShield':'Щит','LLAmelionSword':'Меч','LLAmuletHealth':'Амулет здоровья',
    'LLBookForest':'Учебник стрельбы','LLBounty':'Дневник охотника за головами',
    'LLBow':'Лук браконьера','LLElven':'Эльфийский шлем','LLForest':'Лесной дневник',
    'LLRobe':'Мантия холода','LLStaff':'Посох','LLSunk':'Дневник с затонувшего корабля',
    'LLTheShadow':'Книга','LLTroll':'Оружие против троллей','LLWeapSteel':'Стальной тесак',
    'LLWeaponsClub':'Дубина с захватом душ','LowerPants':'Штаны','LowerShirt':'Рубашка',
    'LowerShoes':'Туфли','MiddleShirt':'Рубашка','Mithril':'Мифриловые сапоги',
    'Mortar':'Ступка и пестик','NecromancerHood':'Капюшон некроманта',
    'NecromancerRobe':'Мантия некроманта','OrcishCuirass':'Орочья кираса',
    'PotionDamageAttrEndurance':'Яд против выносливости','PotionDamageAttrLuck':'Яд против удачи',
    'PotionRestoreEndurance':'Зелье восстановления выносливости','Retort':'Реторта',
    'ScrollStandardCharm':'Свиток очарования','ScrollStandardDetect':'Свиток обнаружения жизни',
    'ScrollStandardOpen':'Свиток взлома','ScrollStandardRestoreAttribLuck':'Свиток восстановления удачи',
    'ScrollStandardRestoreAttribSpeed':'Свиток восстановления скорости',
    'SoulGemEmpty4':'Большой камень душ','SoulGemEmpty5':'Великий камень душ',
    'StaffofCommand':'Посох подчинения существ','StaffofDemoralize':'Посох устрашения',
    'UpperShoes':'Туфли','VarlaStone':'Камень Варла','WeapIron':'Железный лук',
    'WeapSilverDagger':'Серебряный кинжал','WeapSilverWarAxe':'Серебряный топор',
    'WeapSteel':'Стальная булава','WelkyndStone':'Велкиндский камень',
}


def loose_items(body):
    section=body.partition('## Что лежит')[2].partition('## Продавцы')[0]
    for line in section.splitlines():
        if not re.match(r'^\| -?\d',line):
            continue
        coords,item,price,advice,why=map(str.strip,line.strip('|').split('|'))
        name=next((v for k,v in ITEMS.items() if item.startswith(k)),None)
        if name:
            count=item.partition(' × ')[2]
            yield dict(place=name+' · '+coords.split('·')[0].strip(),
                       found=('Количество '+count+'. ' if count else '')+'Цена в монетах '+price+'.',
                       advice=advice,loose=True)
def treasure(mods,path):
    body=read(ROOT/path)
    extra=[]
    for line in body.partition('### Указатель')[2].splitlines():
        if line.startswith('| ') and (key:=ROOM_MODS.get(line.split('|')[1].strip())):
            row=mods[key]
            row['places']=row.get('places',0)+1
            if path not in row['links']:
                row['links'].append(path)
    for spec in TREASURE.strip().splitlines():
        anchor,key,place,found=spec.split('|')
        line=next((l for l in body.splitlines() if l.startswith('| ') and anchor in l),None)
        if not line:
            continue
        advice=line.split('|')[4].strip()
        item=dict(place=place,found=found,advice=advice,source=path)
        if not key:
            extra.append(item)
            continue
        row=mods[key]
        row.setdefault('risks',[]).append(item)
        if path not in row['links']:
            row['links'].append(path)
        if advice=='Убрать':
            row['excess']=True
        if advice=='Спросить Николая':
            row['wait']=True
            if key in {'4400','1895','2727'}:
                row.update(question={'4400':'Оставить ли оба зелья в подвале?',
                    '1895':'Как часто давать герою собирать камни заново?',
                    '2727':'Оставить ли велкиндский камень на украшении в Бруме?'}[key],
                    without={'4400':'В подвале не будет двух сильных зелий.',
                     '1895':'После сбора камни больше не появятся.',
                     '2727':'С украшения нельзя будет взять камень.'}[key],
                    scope=found)
    mods['2225'].setdefault('risks',[]).extend(loose_items(body))
    if 'У двух столов' in body:
        mods['4400'].update(broken=True,found='В домах Брумы и Чейдинхола вещи в письменных столах могли исчезнуть при обновлении содержимого.',
            fixed='Для 0.5.1 подготовили замену двух столов на такие же без обновления содержимого.',
            open='Проверить вещи в столах на старом сохранении. Ранее потерянные вещи исправление не вернёт.')
    return extra
def build():
    sources = archive()
    reports = list(sources)
    extra = []
    repo = ROOT / '.work/ft_047/github'
    release = subprocess.check_output(['git','-c','safe.directory='+repo.as_posix(),
        '-C',repo,'show','v0.5.0:docs/guide/mods.json'])
    mods = {}
    for version, guide in [('0.5.0',release), ('0.5.1',read(repo/'docs/guide/mods.json')),
                           ('0.6.0',read(ROOT/'.work/ft_060_places/github/docs/guide/mods.json'))]:
        for item in json.loads(guide):
            key = item['id']
            row = mods.setdefault(key,dict(id=key,versions=[],links=[]))
            match = re.search(r'nexusmods\.com/oblivionremastered/mods/(\d+)', item['url'])
            row.update(name=item['name'],author=item.get('author'),url=item['url'],
                       nexus=int(match[1]) if match else None,section=SECTIONS[item['category']],
                       effect=item['ru'])
            row['versions'].append(version)

    for line in read(IDEAS/'VERDICTS.md').splitlines():
        if not line.startswith('| '):
            continue
        key,name,verdict,judge,seen,why = map(str.strip,line.strip('|').split('|',5))
        if key=='id':
            continue
        row = mods.setdefault(key,dict(id=key,name=name,versions=[],links=[]))
        row['verdict'] = verdict
        ledger='ideas/oblivion/VERDICTS.md'
        sources[ledger]='Сводная ревизия'
        row['links'].append(ledger)
        if verdict=='keep' and key in SEEN:
            row['found']=SEEN[key]
            row['observed']=key not in {'219','2485','321','4475'}
        if 'nobody watched one run' in why:
            row['open']='Посмотреть, бегут ли спутники в игре.'
        if 'nobody waited three days' in why:
            row['open']='Проверить, появятся ли ресурсы снова через три дня.'
        if key.isdigit():
            row['nexus'] = int(key)
        for file in re.findall(r'\(../../(testcases/reports/[\w.-]+\.md)\)',seen):
            if (ROOT/file).is_file():
                sources[file] = 'Отчёт ревизии'
                row['links'].append(file)
        if verdict=='open':
            row['open'] = 'Осталось подтвердить действие мода в игре.'
            if why.startswith('its files win'):
                row['found']='При загрузке игра выбирает файлы этого мода.'
            if why.startswith('its records are'):
                row['found']='Изменения мода сохранились после объединения с другими модами.'
        if verdict=='repair' and why.startswith('done'):
            row['fixed'] = 'Ревизия подтверждает исправление.'
        if '«Убрать оба»' in why:
            row['owner'] = '27 декабря 2026 года, 17:00. «Убрать оба».'
            row['removed'] = 'Мод убрали в '+('0.5.0' if key=='1272' else '0.5.1')+'.'

    plan = read(ROOT.parent/'OblivionRemastered/plans/180_EPIC_audit_of_mods.md')
    if '| AAA_EOBHookPad, queue 6 | **take out' in plan:
        mods['5799'].update(wait=True,question='Убрать UE4SS Hook Pad MSPR?',
            found='Модуль AAA_EOBHookPad обходил ошибку UE4SS. Наша версия UE4SS уже содержит исправление. Модуль по-прежнему следит за 16 функциями, которые игра не вызывает.',
            advice='Убрать только Hook Pad и проверить запуск игры. Сам загрузчик Mainspring нужен другим модам.')
    mods['1272'].update(effect='Связывает новые предметы и персонажей с их моделями в игре.',
        found='Загрузчик Mainspring делает ту же работу раньше. За 38 запусков мод ничего не изменил.')
    mods['1201']['effect']='При выборе предмета в круговом меню время замедляется.'
    mods['2457']['effect']='Герой может носить несколько колец одновременно.'
    mods['oblivion-ui']['effect']='Заменяет значки оружия и доспехов.'
    mods['3795'].update(found='На открытом воздухе туман отнимал 0,1 миллисекунды на каждом кадре, хотя менялся раз в шесть секунд.',open='Замерить затраты после изменения частоты обновления.')
    mods['2471'].update(found='В версиях с 0.4.1 по 0.4.6 никто не выдавал ключ от башни.',open='Проверить получение ключа после исправления.')
    mods['108'].update(found='У орков и даэдротов не появлялись новые глаза.',open='Проверить глаза остальных существ.')
    mods['oblivion-ui']['found']='Игра не показывала 273 значка доспехов, потому что они лежали в другой папке.'
    mods['2457']['found']='В папке этого мода разместили собственную поддержку четырёх колец.'
    icons='testcases/reports/2026-12-26_komp050_icons_and_glass.md'
    if (ROOT/icons).exists():
        sources[icons]='Проверка значков'
        mods['krinikoblivionicons']['links'].append(icons)
    if any(p.endswith('/review_060.md') for p in reports):
        mods['krinikoblivionbreath']['links'].append(next(p for p in reports if p.endswith('/review_060.md')))
        mods['krinikoblivionbreath']['found']='В раннем варианте 0.6.0 мод отсутствовал.'
    mods['4370']['found']='Игра использует свои файлы. Мод не меняет часы на экране.'
    for key,row in mods.items():
        card = IDEAS / f"nexus-{row.get('nexus')}.md"
        if card.is_file():
            history = owner_history(card)
            if history and not row.get('owner'):
                row['history']=history
            path = card.relative_to(ROOT).as_posix()
            sources[path] = 'Карточка мода'
            row['links'].append(path)
            if not row.get('url'):
                link = re.search(r'https://www.nexusmods.com/oblivionremastered/mods/\d+', read(card))
                if link:
                    row['url']=link[0]
        if row['versions']==['0.6.0'] and not row.get('removed'):
            row['new']=True
        for path in reports:
            if row.get('nexus') and '/mods/'+str(row['nexus'])+')' in read(ROOT/path):
                row['links'].append(path)
    for path in reports:
        if path.endswith('/audit_old_mods.md'):
            extra.extend(faults(mods,path))
        if path.endswith('/audit_treasure.md'):
            extra.extend(treasure(mods,path))
        if path.endswith('/audit_balance.md'):
            balance(mods,path)
        for key, file, finding, fix, remaining in CHECKS:
            if path.endswith('/'+file+'.md') and key in mods:
                row=mods[key]
                if path not in row['links']:
                    row['links'].append(path)
                for field,value in [('found',finding),('fixed',fix),('open',remaining)]:
                    if value:
                        row[field]=value
                if finding:
                    row['broken']=True
    for key,text in REPAIRS.items():
        if key in mods and mods[key].get('fixed'):
            mods[key]['fixed']=text
    for row in mods.values():
        if row.get('balance'):
            row['excess']=row.get('excess',False) or any('Ослабить' in b['advice'] for b in row['balance'])
            if row.get('wait') and row['id'] in WITHOUT:
                row['without']=WITHOUT[row['id']]
        if row.get('verdict')=='open':
            row['open']=OPEN.get(row['id'],row['open'])
    mods['5799']['without']='После удаления Hook Pad настройки модов останутся доступны. Это нужно подтвердить запуском игры.'
    mods['5799']['open']='Осталось замерить, как сам загрузчик влияет на время кадра.'
    mods['4370']['without']='Вид часов не изменится. В черновике 0.6.0 ещё осталась старая строка.'
    mods['1272']['without']='Модели предметов по-прежнему подключает Mainspring.'
    return dict(sources=sources,reports=reports,mods=list(mods.values()),extra=extra)


if __name__=='__main__':
    data=build()
    out=ROOT/'reports/komp_mod_audit.json'
    out.parent.mkdir(exist_ok=True)
    tmp=out.with_suffix('.json.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
    tmp.replace(out)
    print(len(data['mods']),len(data['reports']),len(data['sources']))
