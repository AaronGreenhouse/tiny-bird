import json
R='/home/claude/showcase/project/'
items=[("MightyDreams","Mighty dreams.","796d587bbb54c572fa866056fd3d9bb5","78f7915fd4f264e21b8d4f22d8a6b481","9 s","asleep on the chair back, dreaming she is a bald eagle"),
("SeniorReviewer","Senior reviewer.","8a18521c956361084439baa154a30535","f25fdc68327efd918b25b1420854ce4f","9 s","in reading glasses, reviewing the man's code"),
("TotalBliss","Total bliss.","f4a04a1c7c7dad93199024fd691c05bd","e30f3f3fa4a3f33560df29e856b04cc8","9 s","getting head scritches on the girl's forearm"),
("BigHeart","Big heart.","1046422f726270e51b945f0b80dd6800","42f0430a1c51adcde85f627986cb92b9","9.5 s","comforting the sad girl on a rainy day"),
("PureDinosaur","Pure dinosaur.","c5562cbaf292cf10b5c8271c35f5140c","9330f8ba2e69c598813cbd3a2a308d15","9.5 s","shrieking to guard her box, a T. rex shadow behind her"),
("SnackBurglar","Snack burglar.","23637fce8b5b76e9e4eee4faee8228f4","97c41db45723860273d14289b639fa71","9 s","in a burglar mask, stealing the man's spaghetti noodle"),
("ChiefInspector","Chief inspector.","48c898994df67fe06d9cbd0da6fc3de6","ba8c6b5bf93acd7d83795c7b3297f1d6","8 s","inspecting the man's manuscript, a torn corner in her beak"),
("MightyDreamsRevisited","Mighty dreams. (revisited)","4a3d950bf8c304268759645852464a75","60217ba147051dfdb38cd341e5a68e5e","9 s","asleep on the office chair, dreaming she is a bald eagle"),
("FluffFactory","Fluff factory.","d283a4c4940f0917859eff4b882a2454","bd39bda63880b61f7b2af6e8a9d2b68a","9.8 s","molting, sneezing in a cloud of tiny feathers"),
("KitchenTimer","Kitchen timer.","52df4a02deadd813139c248e4b76fc80","d5e2958eaea7307f0737ea7aaf08dba7","9.8 s","shrieking for the girl after four seconds alone at breakfast"),
("CleanFreak","Clean freak.","60051ccdbe0c842d21faec542702bd1a","ca633a700663039bd2454dd961d45340","9.6 s","spotless and proud after wiping her saucy beak all over the kitchen table"),
("StealthMaster","Stealth master.","54a25a57ea387e89c62d9223c95054a3","65d420b45df6897dce3b72aead1840e3","9 s","dressed as a ninja, face pressed to the wall, pretending not to see the boy waving at her"),
("LivingHat","Living hat.","181d430dc50f98c68e6c961a085caf87","ce8ae00fdacee0a0a393d8d16eb2efb8","9.2 s","in a nightcap, fluffed up and fast asleep on top of the girl's head while she reads"),
("CrumbDetective","Crumb detective.","fd37352d31613dd17500a410c6584b97","b6c69e9b24b1e0f64282169f41cdc28e","9.5 s","in a deerstalker under the kitchen table, holding a magnifying glass over the crumb she is about to eat"),
("FluffyPotato","Fluffy potato.","b90fe6d9b54a0975fc88798e53ee9aa8","99ca181c5a033fe4e543aab95808e0cf","9.6 s","fluffed up like a potato in a bowl of potatoes, a stolen fried potato wedge hanging from her beak, as the girl reaches in"),
("FlockLeader","Flock leader.","1109fad3070de31921108e361c37053a","b4dbbb14e66c822f02a94d6576b192ca","9.5 s","pecking in a pot of wood chips, daydreaming that she leads her flock across a lawn: the family, as cockatiels with their own human heads")]
# Promos: (file stem, title after "Tiny bird. ", PNG asset id, alt text after "The cockatiel ")
promos=[("PromoHappyHanukkah","Happy Hanukkah.","0c88178c740919ca07def720171ee739","sits on a night window sill beside a brass menorah with all nine candles lit, in a bronze helmet and cape, daydreaming that she is a Maccabee before the Temple; the Tiny Bird logo hangs in the window"),
("PromoHappyNewYear","Happy New Year.","29cdec46c3d934c9193f75654131cc2d","stands on the party table at midnight in a party hat, blowing a party horn, while the family in party hats cheers and raises glasses around her (the older brother, in headphones, faces away); fireworks burst in the window and the Tiny Bird logo hangs from a cord")]
def page(title,w,h,body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
a{{color:#f2b632}}a:hover{{color:#ffd27a}}
</style>
</helmet>
<div style="width: {w}px; height: {h}px; position: relative; overflow: hidden; background: #262b40">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
boards={};order=[]
W=4800;H=1600
open(R+'Main.dc.html','w').write(page("Tiny bird. Whole flock.",W,H,
 '<img src="/_blob/6f01016dd1e17d50b12cdebaa80b4933" alt="Tiny bird. Whole flock. The series title card: the Tiny Bird logo with the cockatiel on her branch perch, and all six family members peeking up at her." style="display: block; width: 4800px; height: 1600px">'))
GW=3*2240+2*400
boards['Main.dc.html']=dict(x=(GW-W)//2,y=0,w=W,h=H,title="Tiny bird. Whole flock. (title card)");order.append('Main.dc.html')
for i,(k,hl,png,mp4,dur,desc) in enumerate(items):
    col,row=i%3,i//3
    x=col*(2240+400); y=H+360+row*(1080+360)
    t=f"Tiny bird. {hl}"
    open(R+k+'.dc.html','w').write(page(t,1080,1080,
     f'<img src="/_blob/{png}" alt="{t} The cockatiel {desc}." style="display: block; width: 1080px; height: 1080px">'))
    open(R+k+'Animation.dc.html','w').write(page(t+" (animation)",1080,1080,
     f'<video src="/_blob/{mp4}" poster="/_blob/{png}" controls="" loop="" playsinline="" preload="metadata" aria-label="{t} Animated, {dur}, with sound." style="display: block; width: 1080px; height: 1080px; background: #262b40"></video>'))
    boards[k+'.dc.html']=dict(x=x,y=y,w=1080,h=1080,title=t)
    boards[k+'Animation.dc.html']=dict(x=x+1160,y=y,w=1080,h=1080,title=f"{t} (animation, {dur})",is_interactive=True)
    order+= [k+'.dc.html',k+'Animation.dc.html']
notes={}
rows=(len(items)+2)//3
py=H+360+rows*(1080+360)+300   # promos row, below the canonical grid
notes["promos"]=dict(x=0,y=py-300,text="Promos",kind="title1",maxW=GW)
for j,(k,hl,png,desc) in enumerate(promos):
    t=f"Tiny bird. {hl}"
    open(R+k+'.dc.html','w').write(page(t+" (promo)",1080,1080,
     f'<img src="/_blob/{png}" alt="{t} The cockatiel {desc}." style="display: block; width: 1080px; height: 1080px">'))
    boards[k+'.dc.html']=dict(x=j*1160,y=py,w=1080,h=1080,title=t+" (promo)")
    order.append(k+'.dc.html')
idx={"v":3,"createdOnFiles":{"v":1,"at":"2026-11-30T02:20:00Z"},"title":"Tiny Bird Showcase","launch":{"view":"canvas"},"pages":[],"boards":boards,"order":order,"notes":notes,"designSystems":[]}
json.dump(idx,open(R+'canvas.json','w'),indent=1)
