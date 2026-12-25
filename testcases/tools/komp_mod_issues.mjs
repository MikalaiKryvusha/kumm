// One issue on GitHub for every mod Nikolai has approved and no pack holds. He asked for it on 25 December 2026 13:31 Minsk:
// «по всем модам, что утвердили - оформляйте issue идеи в GH. по мере добавления модов в сборку - будем закрывать issues».
//
//   node testcases/tools/komp_mod_issues.mjs show              every issue as it would be written, nothing is sent
//   node testcases/tools/komp_mod_issues.mjs create [number]   writes those that are missing, one after the other, at most that many
//   node testcases/tools/komp_mod_issues.mjs close <version> <number of the mod> ...   closes them with a link to the release
//
// The number of the mod stands in a comment inside of the issue, so a second run finds it again and writes nothing twice.
// The numbers of the issues are kept in ideas/oblivion/mod_issues.json. No milestone: a version is promised in public by his word alone.
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const REPO = 'MikalaiKryvusha/krinik-oblivion-mod-pack';
const file = (p) => fileURLToPath(new URL('../../' + p, import.meta.url));
const LIST = file('ideas/oblivion/mod_issues.json');
const nexus = new Map(JSON.parse(readFileSync(file('interviews/assets/063/mods.json'), 'utf8')).map((m) => [m.modId, m.name]));

// way: adapt, we fit the mod into the pack · own, we write it ourselves after the idea · look, it is looked at in the game before the decision
const MODS = [
  [4428, 'Bob', 'adapt', 'Благословения действуют сильнее и дольше', 'Благословения святилищ, айлейдских колодцев и магических камней дают больше и держатся дольше.', 'Blessings of shrines, Ayleid wells and magic stones are stronger and last longer.'],
  [732, 'LameJames', 'adapt', 'Гильдия воров ждёт больше краденого', 'До следующего задания Гильдии нужно сбыть скупщикам впятеро больше: от 250 до 5000 золотых.', 'The Thieves Guild asks for five times more fenced goods before the next quest, from 250 to 5000 gold.'],
  [2967, 'SamFisher338', 'adapt', 'Одежда и украшения стоят дороже', 'Наряды, кольца и амулеты стоят дороже, их есть смысл продавать.', 'Clothes and jewellery are worth more, so they are worth selling.'],
  [2716, 'ContextMaker', 'adapt', 'Книги стоят дороже', 'Обычные книги стоят дороже одного золотого. Цены книг навыков остаются прежними.', 'Ordinary books cost more than one gold. Skill books keep their prices.'],
  [1701, 'hexaae', 'adapt', 'Костры обжигают сильнее', 'Костры ранят героя сильнее. Ловушки остаются смертельными, как в игре.', 'Campfires burn the hero harder. Traps stay as deadly as in the game.'],
  [3944, 'Nenina', 'adapt', 'Новые голоса троллей', 'Тролли по-новому рычат, нападают и умирают.', 'Trolls get new sounds for roars, attacks and death.'],
  [3950, 'Nenina', 'adapt', 'Новые голоса огненного атронаха', 'Огненный атронах получает новые звуки атаки, боли и смерти.', 'The flame atronach gets new sounds for attack, pain and death.'],
  [384, 'miken1ke', 'look', 'Другая анимация бега', 'Герой бежит прямее и быстрее перебирает ногами.', 'The hero runs more upright and with quicker steps.'],
  [3787, 'AniHVX', 'adapt', 'Стрелы лежат десять минут', 'Выпущенные стрелы не исчезают десять минут, их можно собрать после боя.', 'Arrows stay in the world for ten minutes, so they can be picked up after a fight.'],
  [2954, 'nathdev', 'own', 'Подсказки в меню алхимии', 'В меню алхимии видно, для каких эффектов у героя есть подходящие травы. Подсказки работают и с геймпадом.', 'The alchemy menu shows the effects the hero has matching ingredients for. It works with a gamepad too.'],
  [259, 'PushTheWinButton', 'adapt', 'Переместиться можно только туда, где герой уже был', 'Метки городов видны на карте с начала игры, но быстро переместиться в город можно только после первого визита.', 'City markers are visible from the start, but fast travel opens after the first visit.'],
  [1496, 'MarinBestGirl', 'adapt', 'Поездки между городами за деньги', 'Из города в город можно поехать за золото.', 'The hero can travel between cities for gold.'],
  [1834, 'Enodoc - Gerald', 'adapt', 'Ворота графств на дорогах', 'На дорогах стоят ворота графств. Надписи на них будут и по-русски.', 'Gates of the counties stand on the roads. Their inscriptions come in Russian too.'],
  [3433, 'Skullzy', 'adapt', 'Фонари вдоль дорог', 'По ночам дороги Сиродила освещены фонарями.', 'Lanterns light the roads of Cyrodiil at night.'],
  [4171, 'monkeyangie', 'adapt', 'Нарядные таверны', 'У придорожных таверн появляются вывески и новые мелочи. Надписи будут и по-русски.', 'Roadside inns get signs and new details. The inscriptions come in Russian too.'],
  [3967, 'monkeyangie', 'adapt', 'Нарядные придорожные святилища', 'Придорожные святилища украшены статуями.', 'Wayshrines are decorated with statues.'],
  [5797, 'Chokamah', 'own', 'Звон корня Нирна слышен дальше', 'Звон корня Нирна слышен вчетверо дальше, и растение легче найти.', 'The chime of a Nirnroot carries four times farther, so the plant is easier to find.'],
  [5672, 'electionis', 'own', 'Мёртвые скелеты не растягиваются', 'Лежащие скелеты больше не растягиваются, как резиновые.', 'Dead skeletons no longer stretch like rubber.'],
  [5505, 'electionis', 'own', 'Вода в колодцах', 'В колодцах городов и у дорог есть вода.', 'The wells of the cities and on the roads hold water.'],
  [5868, 'acai0121', 'own', 'Пар на морозе и капли после дождя', 'На морозе изо рта идёт пар, после дождя и плавания с героя стекают капли.', 'Breath is visible in the cold, and drops run off the hero after rain and swimming.'],
  [2207, 'Maddensterror02', 'adapt', 'Новые звери в каждой местности', 'В лесах, горах и на равнинах живут свои звери, появляются новые виды, шкуры и мясо.', 'Every region has its own animals, with new species, hides and meat.'],
  [4028, 'Maddensterror02', 'adapt', 'Новые призраки и духи', 'В мире появляются новые призраки и духи.', 'New ghosts and spirits appear in the world.'],
  [4173, 'masoelcaveman', 'adapt', 'Новые опасные рыбы', 'В воде живут новые рыбы-убийцы, изредка встречаются гигантские.', 'New slaughterfish live in the water, now and then a giant one.'],
  [2228, 'Regret', 'adapt', 'Звери по-разному встречают героя', 'Одни животные убегают от героя, другие стоят на своём.', 'Some animals flee from the hero, others stand their ground.'],
  [309, 'Arx Vallium', 'adapt', 'Редкие даэдра вдали от врат', 'Даэдра изредка бродят вдали от врат Обливиона. Во время кризиса Обливиона они встречаются чаще.', 'Daedra now and then roam far from the gates. They appear more often during the Oblivion Crisis.'],
  [4040, 'Yofigi', 'adapt', 'Врата Обливиона открываются вновь', 'Через семь дней после закрытия врат на их месте могут открыться новые.', 'Seven days after a gate is closed, a new one may open in its place.'],
  [2973, 'NaiadGirl', 'adapt', 'Войны гоблинов', 'Племена гоблинов крадут друг у друга тотемы и ходят их отбивать.', 'Goblin tribes steal totems from each other and march out to win them back.'],
  [2792, 'Maddensterror02', 'adapt', 'Враги сражаются лучше', 'Враги и звери чаще нападают, уклоняются и ставят блок.', 'Enemies and beasts attack, dodge and block more often.'],
  [4405, 'Drommerenn', 'adapt', 'Живые окрестности Имперского города', 'Оживают пристань, портовый район, ворота и университет магов.', 'The docks, the waterfront, the gateway and the university of mages come to life.'],
  [4497, 'Skullzy', 'adapt', 'Новые дома за стенами городов', 'За городскими стенами появляются новые места и жители, два дома можно купить.', 'New places and people appear outside the city walls, and two houses are for sale.'],
  [3876, 'monkeyangie', 'adapt', 'Ферма и пристань в Пеллс-Гейте', 'В Пеллс-Гейте появляются ферма, пристань и кладбище.', "Pell's Gate gets a farm, a dock and a cemetery."],
  [2727, 'Modr9k', 'look', 'Нарядная Брума', 'На улицах Брумы больше вещей и мелочей.', 'The streets of Bruma hold more things and details.'],
  [4043, 'mistressmiaura', 'adapt', 'Цветущие Эльфийские сады', 'В Эльфийских садах Имперского города растут густые травы и цветы, по вечерам летают светлячки.', 'Lush plants and flowers grow in the Elven Gardens District, with fireflies around them.'],
  [1797, 'WitherAwayyy', 'adapt', 'Новый дом для героя', 'Герой может поселиться в домике Уизера.', "The hero can live in Wither's Lodge."],
  [2892, 'Gerald', 'adapt', 'Безымянные места на острове Имперского города', 'На острове Имперского города появляются небольшие места, которых нет на карте.', 'Small places that are not on the map appear on the Imperial City Isle.'],
];
const WAY = {
  adapt: ['Мы адаптируем его к сборке: проверим конфликты, перевод и скорость.', 'We will adapt it to the pack.'],
  own: ['Мы напишем свой вариант.', 'We will write our own version.'],
  look: ['Сначала посмотрим на него в игре, потом решим, войдёт ли он в сборку.', 'We will look at it in the game first and then decide.'],
};
const mark = (id) => `<!-- komp-mod ${id} -->`;
const body = ([id, author, way, , ru, en]) => {
  const link = `[${nexus.get(id)}](https://www.nexusmods.com/oblivionremastered/mods/${id})`;
  return [`**Что получит игрок.** ${ru}`, `**Откуда идея.** Мод ${link} автора ${author}. ${WAY[way][0]}`,
    'Эту задачу мы закроем, когда изменение выйдет в издании Full.', '---',
    `**What the player gets.** ${en}`, `**Where the idea comes from.** The mod ${link} by ${author}. ${WAY[way][1]}`,
    'We will close this issue when the change is released in the Full edition.', mark(id)].join(String.fromCharCode(10) + String.fromCharCode(10)) + String.fromCharCode(10);
};
const gh = (args, input) => execFileSync('gh', args, { input, encoding: 'utf8', maxBuffer: 1 << 26 });
const load = () => (existsSync(LIST) ? JSON.parse(readFileSync(LIST, 'utf8')) : {});
const keep = (x) => writeFileSync(LIST, JSON.stringify(x, null, 1) + '\n', 'utf8');

const [command, ...rest] = process.argv.slice(2);
for (const m of MODS) if (!nexus.get(m[0])) throw new Error('no name for ' + m[0]);
if (new Set(MODS.map((m) => m[0])).size !== 35) throw new Error('35 mods are approved, the list holds ' + MODS.length);

if (command === 'show') {
  for (const m of MODS) console.log(`### ${m[3]}\n${body(m)}`);
} else if (command === 'create') {
  const there = JSON.parse(gh(['issue', 'list', '-R', REPO, '--state', 'all', '--limit', '500', '--json', 'number,body']));
  const known = load();
  for (const i of there) for (const m of MODS) if (i.body.includes(mark(m[0]))) known[m[0]] = i.number;
  let left = Number(rest[0] ?? MODS.length);
  for (const m of MODS) {
    if (known[m[0]]) { console.log(m[0], 'stands already as', known[m[0]]); continue; }
    if (left-- <= 0) break;
    const url = gh(['issue', 'create', '-R', REPO, '--title', m[3], '--label', 'enhancement', '--label', 'mod pack', '--assignee', '@me', '--body-file', '-'], body(m)).trim();
    known[m[0]] = Number(url.split('/').pop());
    keep(known);   // after every one: a stop in the middle loses none
    console.log(m[0], url);
    await new Promise((r) => setTimeout(r, 1200));
  }
  keep(known);
} else if (command === 'close') {
  const [version, ...ids] = rest;
  const known = load();
  gh(['release', 'view', 'v' + version, '-R', REPO, '--json', 'tagName']);   // no release, no closing
  for (const id of ids) {
    if (!known[id]) throw new Error('no issue for ' + id);
    gh(['issue', 'close', String(known[id]), '-R', REPO, '--reason', 'completed', '--comment', `Вышло в сборке [${version}](https://github.com/${REPO}/releases/tag/v${version}). Released in pack ${version}.`]);
    console.log(id, 'closed', known[id]);
  }
} else { console.error('show | create | close <version> <mod> ...'); process.exit(1); }
