const objects=[]
function pic(n,x,y,w,h,X=x,Y=y,W=w,H=h){objects.push(['pic',n,X,Y,W,H,x,y,w,h])}
function t(s,x,y,w,h=28,z=21,c='151319',align=1){objects.push(['text',s,x,y,w,h,z,c,align])}
function b(n,x,y,w,h,c='EA610E',f='',r=15){objects.push(['box',n,x,y,w,h,c,f,r])}
function line(x,y,X,Y=y,c='18213C',weight=2){objects.push(['line','Rule',x,y,X,Y,c,weight])}
function field(n,x,y,X){line(x,y,X);t('',x,y-28,X-x,28,19);objects.at(-1).push(n)}
const red='790909',white='FFFFFF'
pic('Left corner',0,0,100,207)
pic('Hall exterior',750,0,305,204)
pic('Monogram',108,6,155,140)
pic('Gold divider',308,132,420,18)
pic('Footer',0,1402,1055,89)
pic('Left trim',0,1353,27,49)
pic('Right trim',1028,1353,27,49)
t('श्यामा उत्सव हॉल',269,1,483,93,76,red,2)
t('SHYAMA UTSAV HALL',295,87,448,46,39,red,2)
t('विवाह | पार्टी | रिंग सेरेमनी | वर्षगांठ | जन्मदिन | कॉर्पोरेट कार्यक्रम | धार्मिक आयोजन',100,151,650,29,21,'401010',2)
t('Weddings | Parties | Ring Ceremony | Anniversary | Birthday | Corporate Events | Religious Functions',106,179,642,23,17,'401010',2)
line(90,205,965,205,'DA9A31',1)
pic('Map pin',125,212,30,29)
t('श्यामा कॉम्प्लेक्स, एकंगरडीह, नहर पर, पोस्ट : एकंगरडीह   |   थाना : एकंगरसराय   |   जिला : नालंदा, बिहार – 801301',161,211,813,32,23)
for(const [x,X,s] of [[75,364,'99342 10304  |  95347 65781  |'],[369,704,'shyamautsavhall@navdeepraushan.in   |'],[710,995,'shyamautsavhall.navdeepraushan.in']]){
pic('Contact '+x,x,242,30,30)
t(s,x+34,242,X-x-34,31,20)}
line(54,275,1000,275,'DA9A31',1)
function ribbon(s,x,y,w,h=38,z=25){
pic('Ribbon left '+y,30,394,39,37,x,y,40,h)
pic('Silk '+y,58,397,10,31,x+38,y+2,w-76,h-5)
pic('Ribbon right '+y,382,394,42,37,x+w-40,y,40,h)
t(s,x+32,y,w-64,h,z,white,2)}
pic('Left flourish',222,285,84,49)
pic('Right flourish',749,285,81,49)
ribbon('प्रस्ताव / QUOTATION',303,285,449,51,33)
b('Quotation',41,340,972,39,'ED8100','',19)
for(const [x,l,e,s] of [[72,311,441,'प्रस्ताव संख्या / Quotation No. :'],[479,598,710,'दिनांक / Date :'],[744,878,989,'वैधता / Validity :']]){
t(s,x,343,l-x-4,32,21);field(s,l,368,e)}
for(const x of [459,727])line(x,348,x,368)
b('Customer details',29,412,996,150)
ribbon('ग्राहक विवरण / Customer Details',30,393,395)
for(const [i,s] of ['नाम / Name','पता / Address','प्रखंड / Block','राज्य / State','डाकघर / Post Office','थाना / P.S. (Thana)','जिला / District','संपर्क संख्या / Contact No.'].entries()){
let x=i<4?55:i===7?632:595,y=454+i%4*31.5,l=i<4?194:i===7?830:769
t(s,x,y-24,l-x-13,30);t(':',l-11,y-24,10,30);field(s,l,y,i<3?575:i===3?332:1005)}
t('पिन कोड / PIN :',355,524,129,30);field('PIN',486,548,608)
b('Event details',29,597,617,154)
ribbon('कार्यक्रम विवरण / Event Details',30,578,405)
pic('Banquet interior',649,579,377,181)
for(const [i,s] of ['कार्यक्रम का प्रकार / Event Type','कार्यक्रम की तिथि / Event Date','अनुमानित अतिथि संख्या / No. of Guests (Approx.)','कार्यक्रम का समय / Event Time'].entries()){
let y=641+32*i,l=i===2?482:377
pic('Event icon '+i,50,621+i*31,43,31)
t(s,108,y-23,l-124,30);t(':',l-12,y-23,11,30);field(s,l,y,626)}
b('Facilities',29,789,996,272)
ribbon('हॉल बुकिंग हेतु उपलब्ध सुविधाएँ / Facilities / Hall Booking Includes',30,767,710,40,24)
for(let x of [277,527,775])line(x,813,x,1053,'C4150A',1.5)
const cols=[
['पंडाल / Pandal','टेबल / Tables','मंडप सेट / Mandap Set','दरबान / Doorman','जयमाला कुर्सी /|Jaimala Chair','चेयर / Chairs','जनरेटर (IP) / Generator (IP)'],
['लाइटिंग / Lighting','माली का फूल का काम /|Flower Decoration','गादा / Mattress','वाटर सर्विस के बर्तन /|Water Service Utensils','कैटर (डीजे या लाइट) /|Cater (DJ or Light)','फ्रूट काउंटर / Fruit Counter'],
['फूल की लड़की और लड़का /|Flower Boy & Girl','कुर्सी / Chairs','स्वागतकर्ता लड़की /|Female Welcome Attendant','गुब्बारा डेकोरेशन /|Balloon Decoration','तोरण व वेलकम गेट /|Toran & Welcome Gate'],
['पान काउंटर /|Paan Counter','कूलर / Coolers','एसी / AC','स्टेज / Stage','साउंड सिस्टम /|Sound System','डीजे (साउंड व लाइट) /|DJ (Sound & Light)','डांस फ्लोर / Dance Floor','सोफा / Sofa']]
cols.forEach((col,i)=>{
let x=[54,297,543,795][i],y=i===3?798:810,w=[180,182,184,182][i],u=(1054-y)/col.join('|').split('|').length
let gap=(1054-y-u*.81*col.join('|').split('|').length)/col.length
for(const s of col){
let rows=s.split('|'),h=u*.81*rows.length+gap
b('Check '+s,x,y+h/2-8,25,16,'A00605','FFFFFF',3)
rows.forEach((r,j)=>t(r,x+37,y+gap/2+j*u*.81,w,u*.81,20))
y+=h}})
b('Terms',29,1100,524,254)
ribbon('नियम एवं शर्तें / Terms & Conditions',30,1079,462,40)
;['बुकिंग के कुल शुल्क का 50% अग्रिम (एडवांस) के रूप में देना होगा।','जेनरेटर एवं अन्य मशीनों में गड़बड़ी होने पर स्वयं ठीक करवाना होगा।','बुकिंग की तिथि में परिवर्तन पूर्व सूचना के साथ ही संभव है।','बिजली जेनरेटर से ही दिया जाएगा।','पानी की समुचित व्यवस्था रहेगी।','कोई भी सामान हॉल से बाहर ले जाने की अनुमति नहीं है।','किसी भी प्रकार के नुकसान होने पर उसकी भरपाई करवानी होगी।'].forEach((s,i)=>{
let y=1127+31*i
b('Term '+(i+1),47,y,36,27,'A60504','A60504',13)
t(String(i+1),47,y,36,27,23,white,2)
t(s,91,y-2,454,30,20)})
b('Note',578,1082,447,112)
pic('Bell',589,1083,45,41)
t('नोट / Note :',643,1080,305,37,29,'AA0606')
t('•',617,1113,23,30,31,'AA0606')
t('उपर्युक्त शुल्क अनुमानित है, आवश्यकतानुसार',642,1112,370,27,20)
t('परिवर्तन संभव है।',642,1136,370,26,20)
t('•',617,1158,23,30,31,'AA0606')
t('किसी भी अतिरिक्त सुविधा का शुल्क अलग से देय होगा।',642,1159,373,27,20)
t('की ओर से / For',597,1201,405,36,26,'151319',2)
t('श्यामा उत्सव हॉल',625,1235,353,49,43,'9D0907',2)
t('(Shyama Utsav Hall)',679,1277,248,32,25,'9D0907',2)
pic('Signature left',596,1276,86,35)
pic('Signature right',926,1276,85,35)
line(674,1312,936,1312,'9D0907',1)
field('Signature',614,1362,990)
t('अधिकृत हस्ताक्षर / Authorized Signatory',614,1368,390,34,23,'151319',2)
require('fs').writeFileSync('objects.json',JSON.stringify(objects))
