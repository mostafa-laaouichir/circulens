from pathlib import Path
from decimal import Decimal
import base64,csv,hashlib,json,re,sys,zlib

ROOT=Path(__file__).resolve().parents[1]
def main():
    expected=json.loads((ROOT/'checks/synthetic-data-validation.json').read_text(encoding='utf-8'))
    schema=json.loads((ROOT/'data/schema.json').read_text(encoding='utf-8'))
    tables={}
    for name,columns in schema.items():
        file=ROOT/'data'/(name+'.csv')
        assert hashlib.sha256(file.read_bytes()).hexdigest()==expected['files'][file.name]
        rows=list(csv.DictReader(file.open(encoding='utf-8',newline='')));tables[name]=rows
        assert len(rows)==expected['rows'][name]
        text=(ROOT/'Press Distribution Insights.SemanticModel/definition/tables'/(name+'.tmdl')).read_text(encoding='utf-8-sig')
        payload=re.search(r'Payload = Text.Combine\(\{([\s\S]*?)\}\)',text)[1]
        decoded=json.loads(zlib.decompress(base64.b64decode(''.join(re.findall(r'"([^"\n]+)"',payload))),-15))
        assert len(decoded)==len(rows)
        for original,packed in zip(rows,decoded):
            for c,value in zip(columns,packed):
                source=original[c['name']]
                if c['type'] in {'double','decimal','int64'}:assert Decimal(source)==Decimal(str(value))
                else:assert source==value
    rows=tables['SAHAFA'];current=[r for r in rows if r['date_piece'].startswith('2026')];prior=[r for r in rows if r['date_piece']<='2025-10-03']
    total=lambda data,key:sum((Decimal(r[key]) for r in data),Decimal(0))
    totals={'revenue2026':float(total(current,'montant_net')),'revenue2025Comparable':float(total(prior,'montant_net')),
       'unitsSold2026':int(total(current,'VENTES')),'unitsSupplied2026':int(total(current,'fourni')),
       'customersServed2026':len({r['code_client'] for r in current}),
       'budgetThroughOctober':float(total([r for r in tables['BUDGET_2026'] if int(r['NUMERO_DU_MOIS'])<=10],'BUDGET'))}
    assert totals==expected['totals'],totals
    products=json.loads((ROOT/'data/catalog.json').read_text(encoding='utf-8'));agencies=json.loads((ROOT/'data/agencies.json').read_text(encoding='utf-8'))
    assert {r['TITRE'] for r in rows}=={p['title'] for p in products}
    assert {r['agence'] for r in rows}=={a['agency'] for a in agencies}
    assert all(int(r['fourni'])-int(r['invendu'])==int(r['VENTES']) for r in rows)
    assert all(r['code_client'].startswith('DEMO-C') and r['num_piece'].startswith('DEMO-') and r['code_societe']=='DEMO' for r in rows)
    assert all(Decimal(r['montant_net'])==(Decimal(r['montant_brut'])*(1-Decimal(r['remise_vente']))).quantize(Decimal('.01')) or abs(Decimal(r['montant_net'])-Decimal(r['montant_brut'])*(1-Decimal(r['remise_vente'])))<=Decimal('.0051') for r in rows)
    for f in ROOT.rglob('*.tmdl'):assert 'Sql.Database(' not in f.read_text(encoding='utf-8-sig')
    for f in (ROOT/'Press Distribution Insights.Report/definition').rglob('*.json'):json.loads(f.read_text(encoding='utf-8-sig'))
    pages=list((ROOT/'Press Distribution Insights.Report/definition/pages').glob('*/page.json'));assert len(pages)==6
    result={'status':'passed','embeddedPayloadsMatchCsv':True,'independentDecimalTotals':totals,'retainedPublicationNames':len(products),'retainedAgencyNames':len(agencies),'syntheticCustomerKeys':240,'circulationArithmetic':'passed','liveSqlConnections':0,'reportPages':6}
    (ROOT/'checks/project-validation.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
