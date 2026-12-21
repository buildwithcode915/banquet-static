from pathlib import Path
from base64 import b64encode
import html, subprocess, tempfile, os

root=Path(__file__).resolve().parents[2]
out=root/'output'/'business-card'; out.mkdir(parents=True,exist_ok=True)
brand=(root/'public'/'assets'/'brand-mark.png').read_bytes()
stage=(root/'public'/'assets'/'images'/'inspiration-stage.webp').read_bytes()
brand_uri='data:image/png;base64,'+b64encode(brand).decode()
stage_uri='data:image/webp;base64,'+b64encode(stage).decode()
W,H=360,216

# Shared palette and small vector ornaments keep the art editable and sharp.
def defs():
 return '''<defs>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f8d881"/><stop offset=".45" stop-color="#c38b2a"/><stop offset="1" stop-color="#f6d68a"/></linearGradient>
 <linearGradient id="cream" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff7e6"/><stop offset="1" stop-color="#f6e7c6"/></linearGradient>
 <linearGradient id="wine" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#390400"/><stop offset=".5" stop-color="#650e08"/><stop offset="1" stop-color="#370300"/></linearGradient>
 <clipPath id="photo"><path d="M205 12h131q12 0 12 12v102q-67 20-137 16 20-59-6-130z"/></clipPath>
 <pattern id="leaf" width="44" height="46" patternUnits="userSpaceOnUse"><path d="M4 42C18 33 19 17 38 4M12 37C4 28 6 22 5 17c7 0 12 4 14 9M20 28c-1-10 3-14 8-19 4 7 4 13 0 19M28 19c4 0 9 2 11 7-5 3-10 2-14-2M9 43c-4-2-6-1-8 1" fill="none" stroke="#d6a858" stroke-width=".8" opacity=".48"/></pattern>
 <g id="mark"><image href="BRAND" x="0" y="0" width="100" height="100" preserveAspectRatio="xMidYMid meet"/></g>
 </defs>'''.replace('BRAND',brand_uri)

def trim_marks():
 return '''<g stroke="#555" stroke-width=".35" fill="none"><path d="M12 0v7M348 0v7M0 12h7M353 12h7M12 209v7M348 209v7M0 204h7M353 204h7"/></g>'''

def icon(kind,cx,cy):
 gold='url(#gold)'
 if kind=='rings':
  return f'<g fill="none" stroke="{gold}" stroke-width="2"><circle cx="{cx-5}" cy="{cy}" r="7"/><circle cx="{cx+5}" cy="{cy}" r="7"/><path d="M{cx-1} {cy-10}l2-3 2 3-2 2z" fill="{gold}" stroke="none"/></g>'
 if kind=='cake':
  return f'<g fill="{gold}" stroke="{gold}" stroke-width="1"><path d="M{cx-12} {cy+5}h24v8h-24zM{cx-9} {cy-1}h18v5h-18zM{cx-2} {cy-8}h4v6h-4z"/><path d="M{cx} {cy-12}q-3 3 0 5q3-2 0-5" fill="none"/></g>'
 if kind=='glasses':
  return f'<g fill="none" stroke="{gold}" stroke-width="2"><path d="M{cx-11} {cy-10}l5 14q2 4 5 0l2-5-9-10zM{cx+11} {cy-10}l-5 14q-2 4-5 0l-2-5 9-10zM{cx} {cy-4}v12M{cx} {cy+8}l-4 4M{cx} {cy+8}l4 4"/></g>'
 if kind=='people':
  return f'<g fill="{gold}"><circle cx="{cx}" cy="{cy-7}" r="4"/><circle cx="{cx-10}" cy="{cy-4}" r="3.5"/><circle cx="{cx+10}" cy="{cy-4}" r="3.5"/><path d="M{cx-7} {cy+9}v-6a7 7 0 0114 0v6zM{cx-17} {cy+9}v-5a6 6 0 0110-4v9zM{cx+7} {cy+9}v-9a6 6 0 0110 4v5z"/></g>'
 return f'<path d="M{cx} {cy-12}q-4 5-4 9l4 3 4-3q0-4-4-9M{cx-4} {cy-2}q-5-3-7 0 2 6 11 12 9-6 11-12-2-3-7 0l-4 4z" fill="none" stroke="{gold}" stroke-width="2" stroke-linejoin="round"/>'

def front_svg():
 events=[('rings','WEDDINGS','शादी समारोह'),('cake','BIRTHDAYS','जन्मदिन समारोह'),('glasses','ANNIVERSARIES','सालगिरह समारोह'),('people','CORPORATE EVENTS','कॉर्पोरेट कार्यक्रम'),('hands','RELIGIOUS FUNCTIONS','धार्मिक आयोजन')]
 xs=[48,114,180,246,312]
 parts=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="3.75in" height="2.25in" viewBox="0 0 {W} {H}"><title>Shyama Utsav Hall business card - front</title>{defs()}']
 parts.append('<rect width="360" height="216" fill="url(#cream)"/>')
 parts.append('<rect x="12" y="12" width="336" height="192" rx="9" fill="none" stroke="url(#gold)" stroke-width="1.5"/>')
 # pale brocade texture in the upper-left
 parts.append('<path d="M12 12h190v131H12z" fill="url(#leaf)" opacity=".45"/>')
 parts.append(f'<image href="{stage_uri}" x="198" y="12" width="150" height="132" preserveAspectRatio="xMidYMid slice" clip-path="url(#photo)"/>')
 # gold curve separates venue mark and photo
 parts.append('<path d="M198 12Q220 82 206 142" fill="none" stroke="url(#gold)" stroke-width="4"/>')
 # official emblem and bilingual venue name
 parts.append(f'<image href="{brand_uri}" x="70" y="17" width="56" height="56" preserveAspectRatio="xMidYMid meet"/>')
 parts.append('<text x="98" y="91" text-anchor="middle" font-family="Georgia,serif" font-size="16" font-weight="bold" fill="#74170f">Shyama Utsav Hall</text>')
 parts.append('<path d="M48 99h100" stroke="url(#gold)" stroke-width="1"/>')
 parts.append('<text x="98" y="112" text-anchor="middle" font-family="Mangal,Kokila,serif" font-size="11.5" font-weight="bold" fill="#72150f">श्यामा उत्सव हॉल</text>')
 parts.append('<text x="98" y="123" text-anchor="middle" font-family="Mangal,Kokila,serif" font-size="7.5" fill="#72150f">आपके खास पलों का विशेष स्थान</text>')
 parts.append('<path d="M43 130h110" stroke="url(#gold)" stroke-width=".8"/>')
 parts.append('<text x="98" y="139" text-anchor="middle" font-family="Arial,sans-serif" font-size="5.8" letter-spacing="1.1" fill="#342936">A PLACE FOR YOUR CELEBRATIONS</text>')
 # sweeping maroon event strip
 parts.append('<path d="M12 143Q100 169 188 151T348 144v51q0 9-9 9H21q-9 0-9-9z" fill="url(#wine)"/>')
 parts.append('<path d="M12 143Q100 169 188 151T348 144" fill="none" stroke="url(#gold)" stroke-width="3"/>')
 parts.append('<path d="M12 160h336v40q0 4-4 4H16q-4 0-4-4z" fill="url(#leaf)" opacity=".28"/>')
 for idx,(kind,en,hi) in enumerate(events):
  x=xs[idx]
  parts.append(icon(kind,x,174))
  parts.append(f'<text x="{x}" y="190" text-anchor="middle" font-family="Arial,sans-serif" font-size="4.9" font-weight="bold" fill="#fff2cc">{html.escape(en)}</text>')
  parts.append(f'<text x="{x}" y="199" text-anchor="middle" font-family="Mangal,Kokila,serif" font-size="6.5" fill="#ffe5a5">{hi}</text>')
  if idx<4: parts.append(f'<path d="M{xs[idx]+33} 166v34" stroke="#d29e3c" stroke-width=".7"/>')
 parts.append(trim_marks()+'</svg>')
 return ''.join(parts)

def facade():
 # Editable, decorative line art rather than a fabricated venue photograph.
 return '''<g transform="translate(220 35)" fill="none" stroke="#caa15e" stroke-width=".8" opacity=".74">
 <path d="M3 42L56 7l63 35M10 41h101v72H10zM17 41V28h88v13M14 47h93M23 51v47M98 51v47M31 51v47M90 51v47M20 98h82M6 113h110M0 119h126"/>
 <path d="M43 113V78a17 17 0 0134 0v35M49 112V79a11 11 0 0122 0v33M52 64h28M53 58h26M54 52h24M57 29v-9h18v9M61 20v-5h10v5M26 34h18M82 34h17M4 113v-44h7M109 113V69h7M2 69h12M107 69h13"/>
 <path d="M18 113q0-12 7-17 7 5 7 17M89 113q0-12 7-17 7 5 7 17M38 39h9m27 0h9"/>
 <path d="M11 80q-7-9-4-20 7 2 8 10 1-10 8-12 2 11-5 19M105 82q-7-9-4-20 7 2 8 10 1-10 8-12 2 11-5 19"/>
 </g>'''

def back_svg():
 p=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="3.75in" height="2.25in" viewBox="0 0 {W} {H}"><title>Shyama Utsav Hall business card - back</title>{defs()}']
 p.append('<rect width="360" height="216" fill="url(#cream)"/><rect x="12" y="12" width="336" height="192" rx="9" fill="none" stroke="url(#gold)" stroke-width="1.5"/>')
 p.append('<path d="M13 13h205v192H13z" fill="url(#leaf)" opacity=".32"/>')
 # name and ornamental divider
 p.append('<text x="29" y="37" font-family="Georgia,serif" font-size="15.5" font-weight="bold" fill="#74170f">Dhirendra Prasad Singh</text>')
 p.append('<path d="M29 44h148M99 42l3 3-3 3-3-3z" stroke="#b47b24" stroke-width=".8" fill="#d7a946"/>')
 p.append('<text x="103" y="58" text-anchor="middle" font-family="Mangal,Kokila,serif" font-size="10.5" font-weight="bold" fill="#74170f">धीरेंद्र प्रसाद सिंह</text>')
 # phone icon + both phone numbers
 p.append('<circle cx="39" cy="78" r="10" fill="url(#wine)" stroke="url(#gold)" stroke-width="1"/><path d="M6.62 10.79a15.05 15.05 0 006.59 6.59l2.2-2.2a1 1 0 011.02-.24c1.12.37 2.33.57 3.57.57a1 1 0 011 1v3.5a1 1 0 01-1 1C10.61 21.01 2.99 13.39 2.99 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1.02z" transform="translate(31 70) scale(.65)" fill="#f5cf71"/>')
 p.append('<text x="56" y="76" font-family="Arial,sans-serif" font-size="8.2" fill="#261c1c">99342 10304  |  95347 65781</text>')
 p.append('<text x="56" y="86" font-family="Arial,sans-serif" font-size="6.1" fill="#5f4c44">Call / Contact  |  <tspan font-family="Mangal,Kokila,serif">कॉल / संपर्क</tspan></text>')
 # email
 p.append('<circle cx="39" cy="102" r="10" fill="url(#wine)" stroke="url(#gold)" stroke-width="1"/><path d="M32 99h14v8H32zM32 99l7 5 7-5" fill="none" stroke="#f5cf71" stroke-width="1.2"/>')
 p.append('<text x="56" y="101" font-family="Arial,sans-serif" font-size="7.4" fill="#261c1c">n.navdeepraushan98@gmail.com</text>')
 p.append('<text x="56" y="110" font-family="Arial,sans-serif" font-size="6.1" fill="#5f4c44">Email  |  <tspan font-family="Mangal,Kokila,serif">ईमेल</tspan></text>')
 # address pin and bilingual address, two lines each
 p.append('<circle cx="39" cy="130" r="10" fill="url(#wine)" stroke="url(#gold)" stroke-width="1"/><path d="M39 122q-5 0-5 5 0 4 5 9 5-5 5-9 0-5-5-5zm0 3a2 2 0 110 4 2 2 0 010-4" fill="#f5cf71"/>')
 p.append('<text x="56" y="126" font-family="Mangal,Kokila,serif" font-size="6.3" fill="#261c1c">श्यामा कॉम्प्लेक्स, आशीर्वाद हॉस्पिटल के पास</text>')
 p.append('<text x="56" y="135" font-family="Mangal,Kokila,serif" font-size="6.3" fill="#261c1c">एकंगर डीह, नालंदा, बिहार - 801301</text>')
 p.append('<text x="56" y="145" font-family="Arial,sans-serif" font-size="6.3" fill="#261c1c">Shyama Complex, Near Asirwad Hospital</text>')
 p.append('<text x="56" y="154" font-family="Arial,sans-serif" font-size="6.3" fill="#261c1c">Ekangar Dih, Nalanda, Bihar - 801301</text>')
 p.append('<text x="56" y="163" font-family="Arial,sans-serif" font-size="5.7" fill="#69564d">Address  |  <tspan font-family="Mangal,Kokila,serif">पता</tspan></text>')
 # illustrative venue drawing and sign
 qr_uri='data:image/png;base64,'+b64encode((out.parent/'quotation'/'Hall-QR.png').read_bytes()).decode()
 p.append(f'<image href="{qr_uri}" x="171" y="50" width="48" height="48" preserveAspectRatio="xMidYMid meet"/>')
 p.append(facade())
 p.append('<rect x="262" y="77" width="48" height="27" rx="2" fill="#fff4d9" stroke="#bd8b37" stroke-width=".8"/><image href="'+brand_uri+'" x="278" y="78" width="15" height="15"/><text x="286" y="99" text-anchor="middle" font-family="Georgia,serif" font-size="5.3" font-weight="bold" fill="#76180f">SHYAMA</text><text x="286" y="104" text-anchor="middle" font-family="Arial,sans-serif" font-size="3.8" letter-spacing=".5" fill="#76180f">UTSAV HALL</text>')
 # website and curved burgundy footer panel
 p.append('<circle cx="39" cy="181" r="10" fill="url(#wine)" stroke="url(#gold)" stroke-width="1"/><circle cx="39" cy="181" r="6" fill="none" stroke="#f5cf71" stroke-width=".8"/><path d="M33 181h12M39 175q4 6 0 12M39 175q-4 6 0 12" fill="none" stroke="#f5cf71" stroke-width=".7"/>')
 p.append('<text x="56" y="181" font-family="Arial,sans-serif" font-size="7" fill="#261c1c">shyamautsavhall.navdeepraushan.in</text>')
 p.append('<text x="56" y="190" font-family="Arial,sans-serif" font-size="5.9" fill="#5f4c44">Website  |  <tspan font-family="Mangal,Kokila,serif">वेबसाइट</tspan></text>')
 p.append('<path d="M198 169Q253 178 348 149v46q0 9-9 9H198q24-19 0-35z" fill="url(#wine)" stroke="url(#gold)" stroke-width="2"/>')
 p.append('<text x="279" y="178" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="6.8" fill="#f6d572">Memorable Events, Beautiful Moments</text>')
 p.append('<text x="279" y="191" text-anchor="middle" font-family="Mangal,Kokila,serif" font-size="8.3" fill="#f6d572">यादगार आयोजन, सुंदर पल</text>')
 p.append('<path d="M258 197h35m-17-3 3 3-3 3-3-3z" stroke="#dcae4e" stroke-width=".8" fill="#e4bb5b"/>')
 p.append(trim_marks()+'</svg>')
 return ''.join(p)

front=front_svg(); back=back_svg()
# Combined side-by-side editable master artwork.
master=f'''<svg xmlns="http://www.w3.org/2000/svg" width="7.5in" height="2.25in" viewBox="0 0 720 216"><title>Shyama Utsav Hall bilingual business card, front and back</title><desc>Editable front and back artwork. Each face includes 0.125 inch bleed around a 3.5 by 2 inch trim area. Update the contact details before printing if needed.</desc><g>{front.replace('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="3.75in" height="2.25in" viewBox="0 0 360 216">','').replace('</svg>','')}</g><g transform="translate(360 0)">{back.replace('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="3.75in" height="2.25in" viewBox="0 0 360 216">','').replace('</svg>','')}</g></svg>'''
svg_path=out/'shyama-utsav-hall-business-card.svg'; svg_path.write_text(master,encoding='utf-8')
html_path=out/'render-temp.html'; pdf_path=out/'shyama-utsav-hall-business-card.pdf'
html_path.write_text('<!doctype html><html><head><meta charset="utf-8"><title>Shyama Utsav Hall Business Card</title><style>@page{size:3.75in 2.25in;margin:0}html,body{margin:0;padding:0}.face{width:3.75in;height:2.25in;page-break-after:always}.face:last-child{page-break-after:auto}svg{display:block;width:100%;height:100%}</style></head><body><section class="face">'+front+'</section><section class="face">'+back+'</section></body></html>',encoding='utf-8')
node='node'
chrome=r'C:\Program Files\Google\Chrome\Application\chrome.exe'
playwright='playwright'
js="""const {chromium}=require(process.argv[1]); (async()=>{const b=await chromium.launch({headless:true,executablePath:process.argv[2],args:['--allow-file-access-from-files']});const p=await b.newPage();await p.goto('file:///'+process.argv[3].replaceAll('\\\\','/'),{waitUntil:'networkidle'});await p.pdf({path:process.argv[4],printBackground:true,preferCSSPageSize:true,displayHeaderFooter:false});await b.close()})().catch(e=>{console.error(e);process.exit(1)})"""
subprocess.run([node,'-e',js,playwright,chrome,str(html_path),str(pdf_path)],check=True)
html_path.unlink(missing_ok=True)
print(pdf_path); print(svg_path)
