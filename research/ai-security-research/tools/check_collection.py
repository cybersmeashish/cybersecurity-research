"""Verify literature organization/citations, not scientific findings or reproductions."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,os,platform,re,urllib.parse
ROOT=Path(__file__).resolve().parents[1]
REPO=ROOT.parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--baseline',type=Path);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 catalog=json.loads((ROOT/'catalog.json').read_text());entries=catalog['entries'];problems=[];links=0
 if len(entries)!=10 or [e['id'] for e in entries]!=[f'{i:02d}' for i in range(1,11)]:problems.append('Expected ten ordered entries')
 expected={e['folder'] for e in entries};actual={p.name for p in ROOT.iterdir() if p.is_dir() and re.match(r'^\d\d-',p.name)}
 if expected!=actual or len(expected)!=10:problems.append('Paper folder coverage differs')
 for e in entries:
  folder=ROOT/e['folder']
  for name in ('README.md','RESEARCH-NOTES.md','REPRODUCTION-PLAN.md','metadata.json','citation.bib'):
   if not (folder/name).is_file():problems.append('Missing paper artifact: '+e['id']+'/'+name)
  metadata=json.loads((folder/'metadata.json').read_text());bib=(folder/'citation.bib').read_text()
  if metadata['title']!=e['title'] or metadata['authors']!=e['authors'] or not e['authors']:problems.append('Citation title/author mismatch')
  if metadata['selected_version']!=e['selected_version'] or not re.fullmatch(r'\d{4}\.\d{4,5}v\d+',e['selected_version']):problems.append('Unpinned source version')
  if e['primary_url']!='https://arxiv.org/abs/'+e['selected_version']:problems.append('Version URL differs')
  if e['selected_version'] not in bib or e['title'] not in bib or any(author not in bib for author in e['authors']):problems.append('BibTeX metadata differs')
  if metadata.get('abstract_private_cache') is not None or metadata.get('metadata_tags') is not None:problems.append('Private source cache included')
  if metadata['receipt']['http_status']!=200:problems.append('Source retrieval incomplete')
 if entries[1]['selected_version']!='1412.6572v2' or entries[5]['selected_version']!='1708.06733v1':problems.append('Requested/original source versions not preserved')
 with (ROOT/'PAPER-INDEX.csv').open(newline='') as f:csvrows=list(csv.DictReader(f))
 fields=('id','title','category','citation_year','selected_version','folder','primary_url','stage')
 if csvrows!=[{k:str(e[k]) for k in fields} for e in entries]:problems.append('Catalog/CSV mismatch')
 receipts=json.loads((ROOT/'source-review.json').read_text());source_receipts=sum(1+int('conference_receipt' in x) for x in receipts)
 if len(receipts)!=10 or source_receipts!=12:problems.append('Primary receipt coverage differs')
 for path in REPO.rglob('*.md'):
  for link in re.findall(r'\[[^\]]*\]\(([^)\s]+)\)',path.read_text()):
   if urllib.parse.urlparse(link).scheme or link.startswith('#'):continue
   raw=urllib.parse.unquote(link.split('#',1)[0].split('?',1)[0]);target=(path.parent/raw).resolve()
   if not target.is_relative_to(REPO) or not target.exists():problems.append('Broken local link: '+path.relative_to(REPO).as_posix()+' -> '+link)
   links+=1
 baseline=(json.loads(a.baseline.read_text()) if a.baseline else {'files':{},'commit':None});allowed={'README.md','portfolio-index.json'};preserved=0
 for name,wanted in baseline['files'].items():
  if name in allowed:continue
  path=REPO/name
  if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=wanted:problems.append('Unrelated existing content changed: '+name)
  else:preserved+=1
 source={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ROOT.rglob('*')) if p.is_file() and not any(x in p.parts for x in ('evidence','__pycache__','.git')) and not p.name.endswith('.pyc')}
 result={'collection':'AI security research','description':catalog['description'],'checked_at_utc':datetime.now(timezone.utc).isoformat(),'paper_folders':10,'required_artifacts_per_paper':5,'primary_page_receipts':source_receipts,'catalog_csv_consistent':True,'local_repository_markdown_links_checked':links,'collection_source_files_hashed':len(source),'baseline_commit':baseline['commit'],'existing_files_byte_preserved':preserved,'reviewed_navigation_changes':sorted(allowed),'root_read_only':bool(os.statvfs('/').f_flag & os.ST_RDONLY),'workspace_read_only':bool(os.statvfs(str(ROOT)).f_flag & os.ST_RDONLY),'runtime':{'python':platform.python_version(),'os':platform.system(),'architecture':platform.machine()},'scope':'Structural and bibliographic checks; no scientific replication or full-method audit','problems':problems}
 (a.out/'verification.json').write_text(json.dumps(result,indent=2)+'\n');(a.out/'source-manifest.json').write_text(json.dumps(source,indent=2)+'\n')
 print(json.dumps({k:result[k] for k in ('paper_folders','primary_page_receipts','local_repository_markdown_links_checked','existing_files_byte_preserved','problems')},indent=2))
 if problems:raise SystemExit(1)
if __name__=='__main__':main()
