$ErrorActionPreference='Stop'
node form.cjs
node -e "const sharp=require('sharp');require('./objects.json').forEach((a,i)=>{if(a[0]=='pic'){let [left,top,width,height]=a.slice(6);sharp('../reference.png').extract({left,top,width,height}).toFile(i+'.png')}})"
function rgbValue($hex){[Convert]::ToInt32($hex.Substring(4,2)+$hex.Substring(2,2)+$hex.Substring(0,2),16)}
$app=New-Object -ComObject PowerPoint.Application
$deck=$app.Presentations.Add(0)
$k=595.28/1055
$deck.PageSetup.SlideWidth=595.28
$deck.PageSetup.SlideHeight=841.89
$sl=$deck.Slides.Add(1,12)
$sl.FollowMasterBackground=0
$sl.Background.Fill.ForeColor.RGB=rgbValue 'FFFAEE'
$i=-1
foreach($a in (Get-Content objects.json -Raw | ConvertFrom-Json)){
$i++
$x=$a[2]*$k
$y=$a[3]*$k
$w=$a[4]*$k
$h=$a[5]*$k
switch($a[0]){
'pic' {$o=$sl.Shapes.AddPicture("$pwd\$i.png",0,-1,$x,$y,$w,$h)}
'line' {$o=$sl.Shapes.AddLine($x,$y,$w,$h)
$o.Line.ForeColor.RGB=rgbValue $a[6]
$o.Line.Weight=$a[7]*$k
if($a[7] -eq 1.5){$o.Line.DashStyle=3}}
'box' {$o=$sl.Shapes.AddShape(5,$x,$y,$w,$h)
$o.Adjustments.Item(1)=$a[8]*$k/[Math]::Min($w,$h)
$o.Line.ForeColor.RGB=rgbValue $a[6]
$o.Line.Weight=0.95
if($a[7]){$o.Fill.ForeColor.RGB=rgbValue $a[7]}else{$o.Fill.Visible=0}}
'text' {$o=$sl.Shapes.AddTextbox(1,$x,$y,$w,$h)
$f=$o.TextFrame2
$f.AutoSize=0
$f.WordWrap=0
$f.MarginLeft=0
$f.MarginTop=0
$f.MarginRight=0
$f.MarginBottom=0
$f.VerticalAnchor=3
$r=$f.TextRange
$r.Text=$a[1]
$r.Font.Name=if($a[6] -ge 23){'Georgia'}else{'Arial Narrow'}
$r.Font.NameComplexScript='Nirmala UI'
$r.Font.Bold=-1
$r.Font.Fill.ForeColor.RGB=rgbValue $a[7]
$r.ParagraphFormat.Alignment=$a[8]
$r.Font.Size=$a[6]*$k
if($a[1] -and $r.BoundWidth -gt $w){$r.Font.Size=$r.Font.Size*$w/$r.BoundWidth*0.98}
if(!$a[1]){$o.Name='Fill '+$a[9];continue}
}}
$o.Name="$i "+$a[1]
}
$deck.SaveAs("$pwd\Shyama-Quotation.pptx",24)
$sl.Export("$pwd\preview.png","PNG",1055,1491)
$deck.Close()
