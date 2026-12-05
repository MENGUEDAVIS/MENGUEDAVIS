from pathlib import Path
from html import escape
import base64,io
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'assets'
def photo(name):
 im=Image.open(A/name).convert('RGB');im.thumbnail((900,650));o=io.BytesIO();im.save(o,format='JPEG',quality=85)
 return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
def txt(x,y,s,size=20,color=None,weight=400):return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color or fg}" font-weight="{weight}">{escape(s)}</text>'
def save(name,h,body):
 (A/f'{name}-{theme}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{h}" viewBox="0 0 1000 {h}" role="img"><rect x="1" y="1" width="998" height="{h-2}" rx="24" fill="{bg}" stroke="{line}"/><g font-family="Arial, Helvetica, sans-serif">{body}</g></svg>')
for theme in ['light','dark']:
 bg,fg,muted,line,blue=('#F7FAFD','#142F46','#567084','#DCE8F0','#2677B9') if theme=='light' else ('#0D1C2A','#F3F8FC','#A2B9CA','#253D50','#72BCF1')
 cap=(A/'cap.svg').read_text();import re
 capbody=re.search(r'<svg[^>]*>(.*)</svg>',cap,re.S).group(1)
 b=f'<path d="M620 0H1000V420H820Z" fill="{blue}" opacity=".08"/>'
 for x,y in [(660,80),(790,130),(670,290),(870,330)]:b+=f'<circle cx="{x}" cy="{y}" r="5" fill="{blue}" opacity=".4"/>'
 b+=f'<image href="{photo("portrait.jpg")}" x="732" y="82" width="210" height="238" preserveAspectRatio="xMidYMid slice"/>'
 b+=txt(42,52,'THE WHITE CAP   /   FIELD NOTES',13,blue,700)+txt(42,115,'Jerry Davis',54,fg,700)+txt(44,149,'NDJANA MENGUE',19,muted,600)
 b+=txt(42,214,'Building useful systems.',36,fg,700)+txt(42,256,'Connecting ideas, people',30,blue,600)+txt(42,296,'and opportunities.',30,blue,600)
 b+=txt(42,366,'SYSTEMS & NETWORKS   /   CLOUD   /   APPLIED AI',15,muted,600)+txt(42,398,'Douala, Cameroon  ·  Working across engineering and communities',14,muted)
 save('hero',430,b)
 projects=[('gian','01 / GIAN','From an idea to the next step.',['AI guidance, opportunity discovery and tools','for the teams supporting ambitious projects.'],'gian.jpg','#2643C9','IN PRODUCTION'),('naica','02 / NAICA','Understand infrastructure. Act with context.',['Network assurance, security signals and incident analysis.','Assisted remediation, with human approval.'],None,'#2677B9','ONGOING'),('konnectik','03 / KONNECTIK','Make connectivity easier to access.',['Connecting people with Wi-Fi providers.','Built with Karol Charles Konarski.'],'konnectik.jpg','#C0304A','ONGOING'),('hishin','04 / HISHIN','Give raw footage a first shape.',['Agents prepare a first edit that the creator','can review, refine and make their own.'],'hishin.png','#D2601A','IN PRODUCTION')]
 for slug,title,headline,desc,img,c,status in projects:
  b=txt(36,45,title,16,blue,700)+txt(36,99,headline,27,fg,700)
  for i,s in enumerate(desc):b+=txt(36,142+29*i,s,18,muted)
  b+=txt(36,230,status,12,blue,700)+txt(36,272,'Explore the case study  ↗',16,fg,600)
  if img:b+=f'<rect x="627" y="25" width="348" height="270" rx="14" fill="{c}"/><image href="{photo(img)}" x="637" y="35" width="328" height="250" preserveAspectRatio="xMidYMid meet"/>'
  else:
   for x,y in [(670,90),(860,65),(785,160),(670,235),(903,235)]:b+=f'<path d="M785 160L{x} {y}" stroke="{blue}" stroke-width="2" opacity=".5"/><rect x="{x-23}" y="{y-15}" width="46" height="30" rx="8" fill="{bg}" stroke="{blue}" stroke-width="2"/>'
   b+=f'<circle cx="785" cy="160" r="32" fill="{blue}"/>'+txt(766,167,'N',23,bg,700)
  save(slug,320,b)
 b=txt(36,45,'05 / SOVEREIGNWATCH',16,blue,700)+txt(36,100,'From a signal to its implications.',32,fg,700)+txt(36,146,'An economic intelligence desk: agents prepare analysis, people examine it.',20,muted)+txt(36,204,'OBSERVE    →    CONNECT    →    REVIEW    →    DECIDE',16,blue,600)
 save('sovereignwatch',244,b)
 b=txt(36,48,'BUILDING WITH PEOPLE',16,blue,700)+txt(36,99,'Teach what you learn. Help others build.',32,fg,700)
 for x,title,sub,detail in [(36,'GDG Yaoundé','Organizer & speaker','DevFest, workshops and shared learning'),(370,'AWS community','Student Builder Group IUSJC','Cloud, Bedrock and practical AI agents'),(700,'Localhost Academy','Data & AI teaching','Learning through real projects')]:
  b+=txt(x,159,title,23,fg,700)+txt(x,195,sub,15,blue)+txt(x,229,detail,13,muted)
 save('community',273,b)
 b=txt(36,45,'TOOLS I WORK WITH',16,blue,700)
 for i,(t,d) in enumerate([('Infrastructure','Linux · Windows Server · AD · Networks'),('Cloud & delivery','AWS · Docker · Terraform · GitHub Actions'),('Applied AI','Amazon Bedrock · Strands · Python · APIs'),('Product engineering','TypeScript · React · Django · PostgreSQL')]):
  y=100+i*49;b+=txt(36,y,t,19,fg,700)+txt(310,y,d,19,muted)
 save('stack',290,b)
