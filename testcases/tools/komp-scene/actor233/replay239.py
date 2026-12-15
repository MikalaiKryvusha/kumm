"""Recheck the first native decisions. An incomplete or ambiguous trace fails closed."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import median
from struct import iter_unpack, unpack_from

ROOT = Path(__file__).resolve().parents[4]
TRACE = ROOT/".work/komp112/actor239/events_11784.bin"
POINTS = Path(__file__).resolve().parents[1]/"actor238/points.txt"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def trace():
    raw = TRACE.read_bytes()
    require(sha256(raw).hexdigest() == "03b4cd5aa05e9695f08a9df018af9bbbfa75e2d7d24a0f20ef7559d105cd1701",
            "unexpected live journal")
    count, pid, version, hooks = unpack_from("<4I", raw)
    require((count,pid,version,hooks) == (82687,11784,239,18), "wrong capture")
    return list(iter_unpack("<Q6I", raw[16:16+count*32]))


def verify(rows):
    # Event layout: value, thread, event, ID, base, detail, complete.
    require(all(r[6] == 1 and r[2] < 90 for r in rows), "incomplete or refused")
    totals = Counter(r[2] for r in rows)
    # Counts below describe this capture only. The manager has no fixed
    # population. Check the observed grammar separately from the file digest.
    require(totals[54]==totals[55]==28,
            "lost or extra participants or recursive calls")
    require(totals[45] == totals[46] == 1 and rows[0][2] == 45 and rows[0][0] > 0, "clock/load")
    load = next(i for i,r in enumerate(rows) if r[2] == 46)
    thread = rows[load][1]
    seq = [r for r in rows[load:] if r[1] == thread]
    fixture = [line.split() for line in POINTS.read_text("ascii").splitlines()]
    expected = {int(z[0],16):int(z[1],16) for z in fixture}
    require(len(expected) == len(fixture) == 24, "point count")
    def relevant(r):
        return (39 <= r[2] <= 44 or 50 <= r[2] <= 61 or
                (r[2] == 29 and r[3] in expected) or
                (r[2] == 28 and r[5] in (0x6656A94,0x693E781)) or
                (r[2] == 31 and r[5] == 0x693E842))

    last_tick = 0
    pending = {}
    for i,r in enumerate(rows):
        if relevant(r):
            require(i > load and r[1] == thread, "unrelated thread or load")
        if r[2] == 31:
            require(r[1] not in pending, "overlapping factory calls")
            pending[r[1]] = r
        if r[2] == 32:
            req = pending.pop(r[1],None)
            require(req is not None, "unpaired factory return")
            require(req[4] == r[4] and (not req[0] or (req[0],req[3]) == (r[0],r[3])),
                    "changed factory input")
        if r[2] in (41,42,43,44,50,51,52):
            require(r[0] >= last_tick and r[0] > 0, "missing or nonmonotone clock")
            last_tick = r[0] + (0 if r[2]==43 else r[4])
    require(not pending, "missing factory return")
    used = set()

    def take(i, stage, point=None):
        require(0 <= i < len(seq) and i not in used, ("overlap or end",i))
        item = seq[i]
        require(item[2] == stage and (point is None or item[3] == point), (i,stage,point))
        used.add(i)
        return item

    def roster(i, point, stage):
        header = take(i,57,point)
        require(header[0] == stage and header[4] <= 64, "container")
        result = []
        for n in range(header[4]):
            row = take(i+1+n,stage,point)
            require(row[0] == n and row[4] and 1 <= row[5] <= 64, "row")
            result.append((row[4],row[5]))
        return i+1+len(result), result

    def decision(i, point, stage):
        t = take(i,stage,point)
        require(t[0] > 0 and t[5] == 0, "manager refusal")
        head = take(i+1,53,point)
        require(head[0] == stage and head[4] == 15 and head[5] <= 64, "wrong decision")
        members = []
        for n in range(head[5]):
            r = take(i+2+n,stage+3,point)
            uid, species, packed = r[0], r[4], r[5]
            require(uid and species and (packed>>16, packed&0xFFFF) ==
                    ((80,15) if uid%2 else (99,19)), "face or level")
            members.append((uid,species,packed))
        return i+2+len(members), members

    counters = [0,0,0,0]

    def counts(i):
        r = take(i,56)
        require([r[0],*r[3:6]] == counters, "unexpected provider calls")
        return i+1

    def reads(i, point, origin, site, level_site):
        r = take(i,39,point)
        require(r[0] and r[4:6] == (origin,site), "ambiguous modifier")
        require(take(i+1,41,point)[5] == site, "modifier site")
        require(take(i+2,40,20)[4:6] == (15,level_site), "parent")
        require(take(i+3,42,20)[5] == level_site and take(i+4,44)[5] == level_site, "level site")
        return r[0]

    prepared, consumed, uids, refs = {}, set(), set(), set()
    components, lists = {}, {}
    pairs = Counter()
    constructors = {}
    outstanding = {}
    for i,event in enumerate(seq):
        point = event[3]
        if event[2] == 50:
            require(point in expected and point not in prepared, "repeated point")
            ptr = reads(i-6,point,expected[point],0x6656981,0x665698F)
            require(ptr not in outstanding, "overlapping point storage")
            outstanding[ptr] = point
            choice = take(i-1,28)
            require(choice[4:6] == (1,0x6656A94), "unexpected selection")
            component, source = choice[0], expected[point]
            require(component and components.setdefault(source,component) == component
                    and lists.setdefault(component,source) == source, "wrong list component")
            expected_level = 12 if 0x37F4A <= point <= 0x37F56 else 13 if 0x91E24 <= point <= 0x91E26 else 15
            require(choice[3] == expected_level, "wrong list level")
            claim = take(i,50,point)
            require(claim[0] > 0 and claim[5] == 5, "unclaimed selection")
            counters[0] += 1
            counters[1] += 1
            k = counts(i+1)
            depth_calls = {0x37F54:2, 0x91E54:2, 0x91E65:3, 0x91E66:2, 0x91F82:3}
            for n in range(depth_calls.get(point,int(point>=0x91E24))):
                site = 0x68B5FE9 if point==0x37F54 and n==1 else 0x68B60AC
                require(k < len(seq) and seq[k][2] == 61, "missing nested caller")
                require(take(k,61)[5] == site, "wrong nested caller")
                k += 1
            require(k < len(seq) and seq[k][2] != 61, "extra nested caller")
            k, first = roster(k,point,58)
            k, members = decision(k,point,51)
            require([s for s,n in first for _ in range(n)] == [m[1] for m in members], "wrong order")
            for uid,_,_ in members:
                require(uid == len(uids)+1, "wrong UID sequence")
                uids.add(uid)
            counters[2] += 1
            counters[3] += len(members)
            k, stored = roster(counts(k),point,59)
            require(stored == first[::-1], "unexpected first transfer")
            prepared[point] = (ptr, members, first, k)
        if event[2] == 52:
            require(point in prepared and point not in consumed, "unknown or repeated consumption")
            ptr, members, first, finished = prepared[point]
            enter = take(i-1,29,point)
            require(finished <= i-1 and enter[0] == ptr and enter[4:6] == (expected[point],1), "early consumption")
            k, again = decision(i,point,52)
            require(again == members, "decision changed")
            k = counts(k)
            require(reads(k,point,expected[point],0x693E65D,0x693E66B) == ptr, "wrong source")
            require(take(k+5,43,point)[4:6] == (1,0x693E758), "missing copy")
            k, final = roster(k+6,point,60)
            require(final == first, "unexpected second transfer")
            for _,species,_ in members:
                request = take(k,31)
                require(request[0] == 0 and request[3:6] == (0,species,0x693E842), "wrong factory request")
                k += 1
                ctor = 12 if species == 0x9AD8 else 10
                require(k < len(seq) and seq[k][2] == ctor, "missing or wrong constructor")
                storage = seq[k][0]
                k += 1
                # This stock trace registers a dynamic reference before its
                # constructor returns. Check the same identity at every boundary.
                require(k < len(seq) and not 10 <= seq[k][2] <= 21, "nested constructor")
                ref = take(k,22)
                require(ref[0] == storage and ref[3] and ref[3] not in refs, "registry identity")
                k += 1
                for stage in (23,24,25,ctor+1,33,34,35):
                    if stage == 34:
                        while k < len(seq) and seq[k][2] == 28:
                            require(take(k,28)[5] == 0x6641D3F, "unexpected choice in inventory")
                            k += 1
                    boundary = take(k,stage,ref[3])
                    require(boundary[0] == storage and boundary[4] == int(stage >= 33),
                            "stock base binding or storage changed")
                    k += 1
                result = take(k,32)
                require(storage and result[0]==storage and result[3]==ref[3] and result[4]==species,
                        "invalid returned reference")
                require(storage not in constructors, "ambiguous storage lifetime")
                constructors[storage] = (ctor,ref[3])
                refs.add(result[3])
                k += 1
            require(take(k,30)[0] == ptr, "unexpected point exit")
            require(outstanding.pop(ptr,None) == point, "point lifetime")
            consumed.add(point)
            if len(members)>1:
                pairs["mixed" if len({s for s,_ in first})>1 else "same"] += 1
    require(not outstanding and set(prepared) == consumed == set(expected), "point set")
    require(prepared[0x91E54][2] == [(0x9AD8,1)] and pairs == {"same":3,"mixed":1},
            "lost NPC or pair controls")
    require(uids == set(range(1,1+len(refs))) and counters == [24,24,24,len(refs)], "final identities")
    returned = Counter(r[3] for r in rows if r[2]==32 and r[3] in refs)
    require(returned == Counter(refs), "duplicate factory return")
    # Stock save reconstruction can use the same provisional numeric ID on
    # other storage. Verify the entire observed lifetime of each address.
    history = {storage:[] for storage in constructors}
    for storage,tid,event,ref,_,_,_ in rows:
        if 10 <= event <= 25 and storage in history:
            history[storage].append((tid,event,ref))
    for storage,(ctor,ref) in constructors.items():
        expected_life = [(thread,ctor,0)] + [(thread,n,ref) for n in (22,23,24,25,ctor+1)]
        require(history[storage] == expected_life, "extra or displaced construction")
    for i,r in enumerate(seq):
        if relevant(r):
            require(i in used, ("unmatched event",i))
    require(not any(r[2] == 28 and r[5] == 0x693E781 for r in rows), "repeated local selection")
    return counters, pairs


def rejected(candidate, reason):
    try:
        verify(candidate)
    except ValueError as error:
        label = error.args[0]
        if isinstance(label, tuple):
            label = label[0]
        require(label == reason, ("wrong rejection",reason,error.args))
        return
    raise ValueError(("missed mutation",reason))


if __name__ == "__main__":
    rows = trace()
    print("live check", verify(rows))
    for stage in (50,51,52):
        samples = [r[4]*1e6/rows[0][0] for r in rows if r[2] == stage]
        print(stage,len(samples),median(samples),round(sum(samples),2),max(samples),"us")
    for stage, field in ((39,3),(50,5),(54,5),(56,3),(58,5),(59,4),(60,4),(55,0),(31,4),(32,3)):
        i = next(i for i,r in enumerate(rows) if r[2]==stage and
                 (stage!=31 or r[5]==0x693E842) and (stage!=32 or r[3]==0xFF00083A))
        mutation = list(rows)
        altered = list(rows[i])
        altered[field] ^= 1
        mutation[i] = tuple(altered)
        try:
            verify(mutation)
        except ValueError:
            continue
        raise ValueError(("missed mutation",stage))
    print("PASS 10 altered captures rejected")
    for stage,site in ((28,0x6656A94),(29,None),(31,0x693E842),(41,None),(42,None),(43,None),(44,None)):
        i = next(i for i,r in enumerate(rows) if r[2]==stage and (site is None or r[5]==site)
                 and (stage!=29 or r[3]==0x37F4A))
        changed = list(rows[i])
        mutation = list(rows)
        if stage in (28,29,31):
            if stage==31:
                changed[1] += 1
            # Replace a trailing, unrelated shutdown event, preserving length.
            require(mutation[-1][2] in (16,17,20,21,35,36,38), "shutdown control")
            mutation[-1] = tuple(changed)
            reason = "unrelated thread or load" if stage==31 else "unmatched event"
        else:
            changed[0] = 0
            mutation[i] = tuple(changed)
            reason = "missing or nonmonotone clock"
        rejected(mutation,reason)
    print("PASS 3 extra events and 4 missing timestamps rejected")
    k = next(i for i,r in enumerate(rows) if r[2]==32 and r[3]==0xFF00083A)
    r = rows[k]
    changed = list(rows)
    changed[k] = (*r[:3],0xFF00FFFF,*r[4:])
    j = next(i for i in range(k-1,k-24,-1) if rows[i][2]==10)
    nested = rows[:j+1]+[(*r[:2],s,*r[3:]) for s in (14,15)]+rows[j+1:-2]
    rejected(changed,"invalid returned reference")
    rejected(nested,"nested constructor")
    print("PASS changed unique RefID and nested constructor rejected")
    i = next(i for i,r in enumerate(rows) if r[2]==61)
    j = next(i for i,r in enumerate(rows) if r[2]==31 and r[4:6]==(0x9AD8,0x693E842))
    wrong_type = list(rows)
    for k in (j+1,j+6):
        r = rows[k]
        require(r[2] in (12,13), "unexpected NPC control")
        wrong_type[k] = (*r[:2],r[2]-2,*r[3:])
    rejected(rows[:i]+[rows[-1]]+rows[i+1:],"missing nested caller")
    rejected(rows[:i+2]+[rows[i]]+rows[i+2:-1],"extra nested caller")
    rejected(wrong_type,"missing or wrong constructor")
    for level in (12,13):
        i = next(i for i,r in enumerate(rows) if r[2]==28 and r[3]==level and r[5]==0x6656A94)
        wrong_level = list(rows)
        wrong_level[i] = (*rows[i][:3],15,*rows[i][4:])
        rejected(wrong_level,"wrong list level")
    print("PASS dropped/duplicate nested calls, swapped NPC constructor and two wrong list levels rejected")
    swapped = [((4-r[0],)+r[1:]) if r[2] in (54,55) and r[0] in (1,3) else r for r in rows]
    rejected(swapped,"wrong UID sequence")
    duplicate = next(r for r in rows if r[2]==32 and r[3]==0xFF00083A)
    rejected(rows[:-1]+[duplicate],"unpaired factory return")
    rejected(rows[:-1]+[(duplicate[0],duplicate[1]+1,*duplicate[2:])],"unpaired factory return")
    rejected(rows[:-1]+[(*duplicate[:3],0xFF00FFFF,*duplicate[4:])],"unpaired factory return")
    print("PASS reordered UIDs and duplicate same/other-thread factory returns rejected")
    choices = [i for i,r in enumerate(rows) if r[2]==28 and r[5]==0x6656A94]
    for component in (0,rows[choices[-1]][0]):
        mutation = list(rows)
        i = choices[1]
        mutation[i] = (component,*mutation[i][1:])
        rejected(mutation,"wrong list component")
    print("PASS missing and inconsistent list components rejected")
    i = next(i for i,s in enumerate(rows) if s[2]==22 and s[3]==0xFF00083A)
    j = next(i for i,s in enumerate(rows) if s[2]==39 and s[3]==0x91E27)
    rejected(rows[:j]+rows[i-1:i+5]+rows[j:-6],"extra or displaced construction")
    print("PASS premature registration outside factory rejected")
    a,b = [next(r[0] for r in rows if r[2]==39 and r[3]==point) for point in (0x37F4A,0x37F4B)]
    overlapping = [(a,*r[1:]) if r[0]==b and r[2] in (29,30,39) else r for r in rows]
    rejected(overlapping,"overlapping point storage")
    print("PASS overlapping point storage rejected")
