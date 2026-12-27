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
HeroLeveling,|heroleveling|При навыке 100 из одной порции трав выходит в среднем 1,718 бутылки.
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
Dungeon Detection|2195 321|Расстояние, на котором враги поднимают тревогу, сократилось в четыре раза.|На каком расстоянии в городе должны услышать тревогу?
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
"""


def balance(mods, path):
    lookup = {str(m.get('nexus') or k.removeprefix('krinikoblivion')):m for k,m in mods.items()}
    for line in read(ROOT/path).splitlines():
        if not line.startswith('| ') or '**' not in line:
            continue
        name, _, _, advice = map(str.strip,line.strip('|').split('|'))
        for spec in BALANCE.strip().splitlines():
            prefix, ids, finding, *question = spec.split('|')
            if not name.startswith(prefix):
                continue
            for i, key in enumerate(ids.split()):
                row = lookup[key]
                if path not in row['links']:
                    row['links'].append(path)
                row.setdefault('balance',[]).append(dict(group=name,found=finding,
                    advice=advice.replace('**','')))
                if not i and question and 'Спросить Николая' in advice:
                    row.update(wait=True,question=question[0])
            break
def build():
    sources = archive()
    reports = list(sources)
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
        key,name,verdict,judge,seen,why = map(str.strip,line.strip('|').split('|'))
        if key=='id':
            continue
        row = mods.setdefault(key,dict(id=key,name=name,versions=[],links=[]))
        row['verdict'] = verdict
        if key.isdigit():
            row['nexus'] = int(key)
        for file in re.findall(r'\(../../(testcases/reports/[\w.-]+\.md)\)',seen):
            if (ROOT/file).is_file():
                sources[file] = 'Отчёт ревизии'
                row['links'].append(file)
        if verdict=='open':
            row['open'] = 'Проверка ещё не завершена.'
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
    mods['1272']['found']='Загрузчик Mainspring делает ту же работу раньше. За 38 запусков мод ничего не изменил.'
    mods['4370']['found']='Игра использует свои файлы. Мод не меняет часы на экране.'
    for key,row in mods.items():
        card = IDEAS / f"nexus-{row.get('nexus')}.md"
        if card.is_file():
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
    return dict(sources=sources,reports=reports,mods=list(mods.values()))


if __name__=='__main__':
    data=build()
    out=ROOT/'reports/komp_mod_audit.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(len(data['mods']),len(data['reports']),len(data['sources']))
