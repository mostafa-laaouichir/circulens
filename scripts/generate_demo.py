"""Generate independent demo facts; publication and agency reference names are retained."""
from pathlib import Path
from collections import defaultdict
from datetime import date,timedelta
import base64,csv,hashlib,json,random,re,sys,zlib

ROOT=Path(__file__).resolve().parents[1]
SEED=20261206
MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December']

def m_expression(rows,columns):
    names=[c['name'] for c in columns]
    payload=json.dumps([[r.get(n) for n in names] for r in rows],ensure_ascii=False,separators=(',',':')).encode('utf-8')
    compressor=zlib.compressobj(9,zlib.DEFLATED,-15)
    encoded=base64.b64encode(compressor.compress(payload)+compressor.flush()).decode()
    chunks=',\n        '.join('"'+encoded[i:i+12000]+'"' for i in range(0,len(encoded),12000))
    quote=lambda s:'"'+s.replace('"','""')+'"'
    mapping={'string':'type text','double':'type number','decimal':'Currency.Type','int64':'Int64.Type','dateTime':'type datetime','boolean':'type logical'}
    types=', '.join('{'+quote(c['name'])+', '+mapping[c['type']]+'}' for c in columns)
    return ('let\n    Payload = Text.Combine({'+chunks+'}),\n    Rows = Json.Document(Binary.Decompress(Binary.FromText(Payload, BinaryEncoding.Base64), Compression.Deflate)),\n'
            '    Source = Table.FromRows(Rows, {'+', '.join(map(quote,names))+'}),\n    Typed = Table.TransformColumnTypes(Source, {'+types+'}, "en-US")\nin\n    Typed')

def replace_partition(file,expr):
    text=file.read_text(encoding='utf-8-sig')
    match=re.search(r'(^\tpartition [^\n]+\n\t\tmode: import\n\t\tsource =)[^\n]*(?:\n\t{3,}[^\n]*|\n(?=\n))*',text,re.M)
    if not match:raise ValueError('Partition not found: '+file.name)
    block=match[1]+' ```\n'+'\n'.join('\t\t\t'+line for line in expr.splitlines())+'\n\t\t\t```\n'
    file.write_text(text[:match.start()]+block+text[match.end():],encoding='utf-8')

def generate(seed=SEED):
    rng=random.Random(seed)
    products=json.loads((ROOT/'data/catalog.json').read_text(encoding='utf-8'))
    agencies=json.loads((ROOT/'data/agencies.json').read_text(encoding='utf-8'))
    trades=['Aurora Retail','Cedar Markets','Summit Stores']
    prefixes=['Harbor','Willow','Cedar','Oak','Silver','Summit','Northgate','Bluebird','Meadow','Maple','Evergreen','River']
    suffixes=['News','Press Corner','Bookshop','Newsstand','Reading Room','Media Shop','Stationery','City Books','News Outlet','Reading Hub']
    customers=[]
    for i in range(240):
        a=agencies[i%len(agencies)]
        trade=trades[i%3] if i%8==0 else 'Independent retail'
        name=(trade+' - Branch '+str(i//8+1)) if i%8==0 else prefixes[i%12]+' '+suffixes[(i//12)%10]+' '+str(i//120+1)
        customers.append({'id':f'DEMO-C{i+1:04}','name':name,'agency':a['agency'],'region':a['region'],'agencyCode':f'A{i%len(agencies)+1:02}','trade':trade,'segment':'Modern Trade' if i%8==0 else ['Newsstands','Bookshops','Other retail'][i%3]})
    prices={p['title']:rng.randint(45,180)/10 if p['category']=='Daily Newspapers' else rng.randint(200,950)/10 for p in products}
    facts=[];current=date(2025,1,1);last=date(2026,10,3)
    while current<=last:
        for n in range(72):
            p=products[rng.randrange(len(products))];c=customers[rng.randrange(len(customers))]
            supplied=rng.randint(5,125);rate=.46+rng.random()*.42
            sold=max(1,min(supplied,round(supplied*rate)))
            unit=round(prices[p['title']]*(1.06 if current.year==2026 else 1),2)
            gross=round(sold*unit,2);discount=rng.choice([0,.05,.1,.15]);net=round(gross*(1-discount),2)
            facts.append({'date_piece':current.isoformat(),'date_ramassage':(current+timedelta(days=1)).isoformat(),
                'type_piece':'Invoice','comptabilisation':'Posted','code_societe':'DEMO','num_piece':f'DEMO-{current:%Y%m%d}-{n+1:03}',
                'code_agence':c['agencyCode'],'agence':c['agency'],'code_client':c['id'],'client':c['name'],
                'type_facturation':'Credit','type_produit':p['category'],'titre_parent':p['title'],'code_produit':p['code'],
                'libelleProduit':p['title'],'num_edition':f'{current:%Y%m%d}','fourni':supplied,'invendu':supplied-sold,
                'prix_unitaire':unit,'montant_brut':gross,'montant_net':net,'remise_vente':discount,
                'TITRE':p['title'],'Segment':c['segment'],'Modern_trade':c['trade'],'REGION':c['region'],
                'VENTES':sold,'ORIGINE':p['origin'],'Mois_Num':current.month,'STATUT_CLIENT':'New' if int(c['id'][-4:])>216 else 'Existing'})
        current+=timedelta(days=1)
    aggregates=defaultdict(float);trade_aggregate=defaultdict(float)
    for r in facts:
        if r['date_piece'][:4]=='2025':
            aggregates[(r['Mois_Num'],r['type_produit'],r['ORIGINE'])]+=r['montant_net']
            if r['Modern_trade'] in trades:trade_aggregate[(r['Mois_Num'],r['Modern_trade'])]+=r['montant_net']
    prior=[{'MOIS':MONTHS[m-1],'CATEGORIE':cat,'ORIGINE':origin,'CA':round(v,2)} for (m,cat,origin),v in sorted(aggregates.items())]
    budgets=[{'MOIS':MONTHS[m-1],'NUMERO_DU_MOIS':m,'CATEGORIE':cat,'ORIGINE':origin,'BUDGET':round(v*rng.uniform(1.00,1.30),2)} for (m,cat,origin),v in sorted(aggregates.items())]
    trade_prior=[{'MOIS':MONTHS[m-1],'NUMERO_DU_MOIS':m,'MODERN_TRADE':trade,'CA':round(v,2)} for (m,trade),v in sorted(trade_aggregate.items())]
    trade_budget=[{'MOIS':MONTHS[m-1],'NUMERO_DU_MOIS':m,'MODERN_TRADE':trade,'BUDGET':round(v*rng.uniform(1.02,1.27),2)} for (m,trade),v in sorted(trade_aggregate.items())]
    lookup=[{'TITRE':p['title'],'CODE_TITRE':p['code'],'TITRE_2':p['title'],'CATEGORIE':p['category'],'ORIGINE':p['origin']} for p in products]
    image_urls=json.loads((ROOT/'data/publication-images.json').read_text(encoding='utf-8'))
    images=[{'IMAGE':image_urls[p['title']],'TITRE':p['title'],'CATEGORIE':p['category'],'ORIGINE':p['origin']} for p in products]
    modern=[{'CODE_SAHAFA':c['id'],'CLIENT':c['name'],'MODERN_TRADE':c['trade']} for c in customers if c['trade'] in trades]
    return {'SAHAFA':facts,'CA_2025':prior,'BUDGET_2026':budgets,'CA_MODERN_TRADE':trade_prior,'BUDGET_MODERN_TRADE':trade_budget,'TABLE DE CORRESPONDANCE V2':lookup,'IMAGES':images,'CLIENTS_MODERN_TRADE':modern}

def write_project(seed=SEED):
    schema=json.loads((ROOT/'data/schema.json').read_text(encoding='utf-8'))
    tables=generate(seed);model=ROOT/'Press Distribution Insights.SemanticModel/definition/tables'
    for name,rows in tables.items():
        fields=[x['name'] for x in schema[name]]
        with (ROOT/'data'/(name+'.csv')).open('w',newline='',encoding='utf-8') as f:
            writer=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows)
        replace_partition(model/(name+'.tmdl'),m_expression(rows,schema[name]))
    current=[r for r in tables['SAHAFA'] if r['date_piece'].startswith('2026')]
    prior=[r for r in tables['SAHAFA'] if r['date_piece']<='2025-10-03']
    validation={'seed':seed,'classification':'synthetic customers, transactions, amounts and quantities; retained publication and agency names','reportDate':'2026-10-03',
      'rows':{k:len(v) for k,v in tables.items()},'totals':{'revenue2026':round(sum(r['montant_net'] for r in current),2),'revenue2025Comparable':round(sum(r['montant_net'] for r in prior),2),'unitsSold2026':sum(r['VENTES'] for r in current),'unitsSupplied2026':sum(r['fourni'] for r in current),'customersServed2026':len({r['code_client'] for r in current}),'budgetThroughOctober':round(sum(r['BUDGET'] for r in tables['BUDGET_2026'] if r['NUMERO_DU_MOIS']<=10),2)},
      'files':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'data').glob('*.csv'))}}
    (ROOT/'checks/synthetic-data-validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf-8')
    return validation

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8');print(json.dumps(write_project(),indent=2))
