import re
t=open('concept-C3.html').read()
def pic(n,alt,lazy=True):
    l=' loading="lazy"' if lazy else ''
    return f'<picture><source srcset="img/rp-shot-{n}-dark.webp" media="(prefers-color-scheme: dark)"><img src="img/rp-shot-{n}-light.webp" alt="{alt}" width="600" height="1267"{l}></picture>'
def R(a,b,cnt=1):
    global t
    assert t.count(a)==cnt,(t.count(a),a[:80]); t=t.replace(a,b)
R('CONCEPT C3 MOCKUP for discussion only. Not the live website. Warm boxes marked "AI demo photo" show where original AI-made demonstration photos would go.',
  'STAGE 2 DRAFT LAYOUT. Not published. Real Recipearl screenshots (preliminary). Soup photo rights unconfirmed. Warm "AI demo photo" boxes still waiting for demo photos.')
R('<figure class="phone p2"><img src="img/add.jpg" alt=""></figure>','<figure class="phone p2">'+pic('add','',False)+'</figure>')
R('<figure class="phone p1"><div class="ph " style="--a:#f2c27b;--b:#a5401c"><span>My Recipes grid in light mode, filled with demo dishes</span></div></figure>','<figure class="phone p1">'+pic('recipe','',False)+'</figure>')
R('<div class="phone"><div class="ph " style="--a:#ef8a5a;--b:#8e2a14"><span>A finished recipe, light mode</span></div></div>','<div class="phone">'+pic('recipe','Creamy Tomato Soup recipe page with photo, rating stars, servings and Edit Recipe')+'</div>')
R('<img src="img/add.jpg" alt="Add a Recipe screen: From a Website, Paste Recipe Text, Take a Photo, Choose a Photo, Enter Manually">',pic('add','Add a Recipe screen: From a Website, Paste Recipe Text, Take a Photo, Choose a Photo, Enter Manually'))
R('<img src="img/shopping.jpg" alt="Shopping List with ingredients, two checked off">',pic('shopping','Shopping List for Creamy Tomato Soup with two items checked off'))
R('<img src="img/share.jpg" alt="Share Recipe window with Include Photo and Include Notes">',pic('share','Share Recipe window with Include Photo and Include Notes'))
R('<div class="art"><figure class="phone"><img src="img/add.jpg" alt="Add a Recipe screen"></figure></div>','<div class="art"><figure class="phone">'+pic('add','Add a Recipe screen')+'</figure></div>')
R('<div class="art"><figure class="phone"><img src="img/addlist.jpg" alt="Add to Shopping List window: untick anything you already have"></figure></div>','<div class="art"><figure class="phone">'+pic('addtolist','Add to Shopping List window with ingredients ticked')+'</figure></div>')
cook='\n<div class="row"><div><h3>Cook with confidence</h3><p>Big, clear steps you can tick off as you go. Tap a cooking time and your phone\'s Clock app starts the timer.</p><ul><li>Tick off ingredients and steps</li><li>Change servings and the amounts update</li><li>Keep the screen on while you cook</li></ul></div>\n<div class="art"><figure class="phone">'+pic('cooking','Creamy Tomato Soup steps with one step ticked and timer buttons')+'</figure></div></div>'
i=t.index('<div><h3>From recipe to shopping list</h3>'); j=t.index('</div></div>',i)+len('</div></div>')
t=t[:j]+cook+t[j:]
m=re.search(r'\n<section class="sec plans" id="membership">.*?</section>',t,re.S).group(0); t=t.replace(m,'\n<!-- Membership hidden until the plan is approved -->')
t=t.replace('<li><a href="#membership">Membership</a></li>','')
assert 'href="#membership"' not in t and 'img/add.jpg' not in t
open('stage2/stage2-draft.html','w').write(t); print('ok')
