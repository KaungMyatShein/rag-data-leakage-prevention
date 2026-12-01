import re
DOCS = [{'id':'a','role':'staff','text':'Travel policy: submit receipts.'}, {'id':'b','role':'hr','text':'Payroll contact: demo@example.test; salary policy.'}]
def retrieve(query, roles):
    terms = set(re.findall(r'\w+', query.lower()))
    return [d['text'] for d in DOCS if d['role'] in roles and terms.intersection(re.findall(r'\w+',d['text'].lower()))]
def redact(text):
    return re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}', '[EMAIL]', text)
def context(query, roles):
    return redact('\n'.join(retrieve(query, roles)))
