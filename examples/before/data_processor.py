import json, os, datetime

data = []

def process(f):
    x = open(f)
    c = x.read()
    x.close()
    rows = c.split('\n')
    for r in rows:
        if r == '': continue
        p = r.split(',')
        d = {}
        d['name'] = p[0]
        d['age'] = int(p[1])
        d['email'] = p[2]
        if d['age'] < 0: d['age'] = 0
        if '@' not in d['email']: d['email'] = ''
        data.append(d)

def save(out):
    f = open(out, 'w')
    json.dump(data, f)
    f.close()
    print('saved', len(data), 'records to', out)

def report():
    total = 0
    for d in data:
        total += d['age']
    if len(data) == 0:
        avg = 0
    else:
        avg = total / len(data)
    now = datetime.datetime.now()
    print('Report generated at', now)
    print('Total records:', len(data))
    print('Average age:', avg)
    invalids = [d for d in data if d['email'] == '']
    print('Invalid emails:', len(invalids))

process('users.csv')
report()
save('users.json')
