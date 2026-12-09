"""Builds the Hearthwell Kitchen demo pages into <repo>/hearthwell-kitchen/."""
import json, sys, html, os

ROOT = sys.argv[1]
SITE = 'https://lippyroboticslabs.com'
BASE = '/hearthwell-kitchen'
OUT = os.path.join(ROOT, 'hearthwell-kitchen')
FINAL = os.path.exists(os.path.join(OUT, 'img', 'hearty-beef-stew-1536.webp'))

def imgs(slug):
    if FINAL:
        return dict(hero=f'{BASE}/img/{slug}-1536.webp', hero_s=f'{BASE}/img/{slug}-800.webp',
                    card=f'{BASE}/img/{slug}-800.webp', sq=f'{BASE}/img/{slug}-square.webp')
    p = f'{BASE}/img/{slug}-placeholder.webp'
    return dict(hero=p, hero_s=p, card=p, sq=p)

ICON = ('<svg viewBox="0 0 48 48" aria-hidden="true">'
        '<circle cx="24" cy="24" r="24" fill="#2e4636"/>'
        '<path d="M24 7.5c3.6 4.1 5.6 7 5.6 10.1a5.6 5.6 0 0 1-11.2 0c0-2.2 1-3.9 2.7-5.6.2 2.1 1.2 3.3 2.6 3.6-.6-2.7-.4-5.2.3-8.1z" fill="#e6b48c"/>'
        '<path d="M10.5 25h27a13.5 13.5 0 0 1-27 0z" fill="#fbfaf7"/>'
        '<rect x="17" y="39" width="14" height="2.6" rx="1.3" fill="#fbfaf7"/></svg>')
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
I_DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
I_PRINT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9V3h12v6M6 18H4v-7h16v7h-2M7 14h10v7H7z"/></svg>'
I_SHARE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>'
I_MENU = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 48 48'%3E%3Ccircle cx='24' cy='24' r='24' fill='%232e4636'/%3E"
           "%3Cpath d='M24 7.5c3.6 4.1 5.6 7 5.6 10.1a5.6 5.6 0 0 1-11.2 0c0-2.2 1-3.9 2.7-5.6.2 2.1 1.2 3.3 2.6 3.6-.6-2.7-.4-5.2.3-8.1z' fill='%23e6b48c'/%3E"
           "%3Cpath d='M10.5 25h27a13.5 13.5 0 0 1-27 0z' fill='%23fbfaf7'/%3E%3C/svg%3E")

NAV = [('Home', f'{BASE}/', 'home'), ('Recipes', f'{BASE}/recipes/', 'recipes'),
       ('Dinners', f'{BASE}/recipes/#dinners', 'dinners'), ('Desserts', f'{BASE}/recipes/#desserts', 'desserts'),
       ('About', f'{BASE}/about/', 'about')]

def brand(tag='a'):
    return f'<a class="brand" href="{BASE}/" aria-label="Hearthwell Kitchen home">{ICON}<span class="wm"><b>Hearthwell</b><small>KITCHEN</small></span></a>'

def page(title, desc, path, body, current, head_extra='', og_image=None):
    url = SITE + path
    nav = ''.join(f'<li><a href="{h}"' + (' aria-current="page"' if k == current else '') + f'>{n}</a></li>' for n, h, k in NAV)
    fnav = ''.join(f'<a href="{h}">{n}</a>' for n, h, k in NAV)
    og = f'<meta property="og:image" content="{SITE}{og_image}">\n' if og_image else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#fbfaf7">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{'article' if og_image else 'website'}">
<meta property="og:site_name" content="Hearthwell Kitchen">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
{og}<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Nunito+Sans:wght@400;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{BASE}/assets/hw.css">
{head_extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="announce">Simple, comforting recipes for everyday home cooking</div>
<header class="site-head">
  <div class="wrap head-row">
    {brand()}
    <nav aria-label="Main">
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu">{I_MENU}</button>
      <ul class="menu" id="menu">{nav}</ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-foot">
  <div class="wrap foot-row">
    <div>
      {brand()}
      <p>Comforting, everyday recipes written in plain, simple steps.</p>
    </div>
    <nav class="foot-nav" aria-label="Footer">{fnav}</nav>
  </div>
  <div class="wrap disclose">Hearthwell Kitchen is a demonstration website by <a href="https://lippyroboticslabs.com/">Lippy Tech Labs</a>, made for showing and testing recipe importing. The recipes are original examples, and the food photos are created with AI. &copy; 2026 Patrick Evan Lippy. All rights reserved.</div>
</footer>
<script src="{BASE}/assets/hw.js"></script>
</body>
</html>
'''

def card(r):
    im = imgs(r['slug'])
    return (f'<a class="card" href="{BASE}/{r["slug"]}/"><img src="{im["card"]}" alt="{html.escape(r["alt"])}" width="800" height="600" loading="lazy">'
            f'<div class="cbody"><span class="cat">{r["cat"]}</span><h3>{r["name"]}</h3><p>{r["short"]}</p>'
            f'<span class="time">{CLOCK}{r["total_txt"]}</span></div></a>')

def ld(r):
    im = imgs(r['slug'])
    url = f'{SITE}{BASE}/{r["slug"]}/'
    data = {
        '@context': 'https://schema.org', '@type': 'Recipe',
        'name': r['name'], 'description': r['desc'],
        'image': [SITE + im['hero'], SITE + im['sq']] if FINAL else [SITE + im['hero']],
        'author': {'@type': 'Organization', 'name': 'Hearthwell Kitchen', 'url': f'{SITE}{BASE}/'},
        'publisher': {'@type': 'Organization', 'name': 'Hearthwell Kitchen'},
        'datePublished': '2026-12-09', 'url': url, 'mainEntityOfPage': url,
        'prepTime': r['prep'], 'cookTime': r['cook'], 'totalTime': r['total'],
        'recipeYield': r['yld'], 'recipeCategory': r['category'], 'recipeCuisine': 'American',
        'keywords': r['keywords'],
        'recipeIngredient': [i for g in r['ingredients'] for i in g[1]],
        'recipeInstructions': [{'@type': 'HowToStep', 'position': n + 1, 'text': s, 'url': f'{url}#step-{n + 1}'} for n, s in enumerate(r['steps'])],
    }
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=2).replace('</', '<\\/') + '\n</script>\n'

def recipe_page(r, other):
    im = imgs(r['slug'])
    ings = ''
    for group, items in r['ingredients']:
        if group: ings += f'<li class="ing-group" aria-hidden="false">{group}</li>'
        ings += ''.join(f'<li><label><input type="checkbox"><span>{html.escape(i)}</span></label></li>' for i in items)
    steps = ''.join(f'<li id="step-{n + 1}">{html.escape(s)}</li>' for n, s in enumerate(r['steps']))
    notes = ''.join(f'<li>{n}</li>' for n in r['notes'])
    facts = ''.join(f'<div><span>{k}</span><b>{v}</b></div>' for k, v in r['facts'])
    body = f'''<div class="narrow">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{BASE}/">Home</a> › <a href="{BASE}/recipes/#{r['cat_id']}">{r['cat']}</a> › {r['name']}</nav>
  <header class="post-head">
    <span class="kicker">{r['cat']}</span>
    <h1>{r['name']}</h1>
    <p class="lede">{r['lede']}</p>
    <div class="byline"><span>By the Hearthwell Kitchen team</span><span class="dot"></span><span>Updated December 9, 2026</span><span class="dot"></span><span>{r['total_txt']}</span></div>
    <div class="post-actions">
      <a class="btn btn-solid" href="#recipe">{I_DOWN}<span>Jump to Recipe</span></a>
      <button class="btn btn-line" type="button" data-print>{I_PRINT}<span>Print Recipe</span></button>
    </div>
  </header>
  <figure class="hero"><img src="{im['hero']}" srcset="{im['hero_s']} 800w, {im['hero']} 1536w" sizes="(max-width: 800px) 100vw, 720px" alt="{html.escape(r['alt'])}" width="1536" height="1024" fetchpriority="high"><figcaption class="ai-note">Photo created with AI.</figcaption></figure>
  <article class="post">
{r['article']}
  </article>
  <section class="rcard" id="recipe" aria-labelledby="rc-title">
    <div class="rcard-top">
      <div>
        <span class="kicker">Recipe</span>
        <h2 id="rc-title">{r['name']}</h2>
        <p class="desc">{r['desc']}</p>
        <div class="card-actions">
          <button class="btn btn-solid" type="button" data-print>{I_PRINT}<span>Print</span></button>
          <button class="btn btn-line" type="button" data-share>{I_SHARE}<span>Share</span></button>
        </div>
      </div>
      <img src="{im['sq']}" alt="" width="200" height="200" loading="lazy">
    </div>
    <div class="facts">{facts}</div>
    <div class="rbody">
      <h3>Ingredients</h3>
      <ul class="ing">{ings}</ul>
      <h3>Instructions</h3>
      <ol class="steps">{steps}</ol>
      <div class="rnotes"><h4>Notes</h4><ul>{notes}</ul></div>
    </div>
    <div class="rmeta"><span><b>Course:</b> {r['category']}</span><span><b>Cuisine:</b> American</span><span><b>Keywords:</b> {r['keywords']}</span></div>
  </section>
  <section class="more">
    <h2>You might also like</h2>
    <div class="cards">{card(other)}</div>
  </section>
</div>'''
    return page(f"{r['name']} | Hearthwell Kitchen", r['desc'], f'{BASE}/{r["slug"]}/', body, r['cat_id'], ld(r), im['hero'])

# ------------------------------------------------------------------ content
STEW = dict(
    slug='hearty-beef-stew', name='Homemade Hearty Beef Stew', cat='Dinners', cat_id='dinners', category='Main Course',
    alt='A bowl of hearty beef stew with tender beef, potatoes, carrots and peas, topped with fresh parsley',
    short='Tender beef, potatoes and carrots in a rich, savory gravy. Pure comfort in a bowl.',
    lede='Tender chunks of beef, soft potatoes and sweet carrots, slowly simmered in a rich, savory gravy. This is the stew to make on a chilly weekend.',
    desc='A classic, cozy beef stew with tender beef, potatoes, carrots and peas, simmered slowly in a rich and savory gravy.',
    prep='PT25M', cook='PT2H45M', total='PT3H10M', total_txt='3 hrs 10 mins', yld='6 servings',
    facts=[('Prep', '25 mins'), ('Cook', '2 hrs 45 mins'), ('Total', '3 hrs 10 mins'), ('Servings', '6')],
    keywords='beef stew, comfort food, one-pot dinner',
    ingredients=[(None, [
        '2½ lb (1.1 kg) beef chuck roast, cut into 1½-inch cubes',
        '1 teaspoon kosher salt, plus more to taste',
        '½ teaspoon black pepper',
        '3 tablespoons all-purpose flour',
        '3 tablespoons olive oil, divided',
        '1 large yellow onion, chopped',
        '3 cloves garlic, minced',
        '2 tablespoons tomato paste',
        '1 cup (240 ml) dry red wine or extra beef broth',
        '4 cups (950 ml) low-sodium beef broth',
        '1 tablespoon Worcestershire sauce',
        '2 bay leaves',
        '1 teaspoon dried thyme',
        '1½ lb (680 g) Yukon Gold potatoes, cut into 1-inch chunks',
        '4 medium carrots, cut into 1-inch pieces',
        '2 celery stalks, sliced',
        '1 cup (140 g) frozen peas',
        '2 tablespoons chopped fresh parsley, for serving',
    ])],
    steps=[
        'Pat the beef dry with paper towels. Season it with the salt and pepper, then toss with the flour until lightly coated.',
        'Heat 2 tablespoons of the oil in a large Dutch oven over medium-high heat. Brown the beef in two batches, about 3 to 4 minutes per side, adding the remaining oil as needed. Move the browned beef to a plate.',
        'Turn the heat down to medium. Add the onion and cook for about 5 minutes, until soft. Stir in the garlic and tomato paste and cook for 1 minute more.',
        'Pour in the wine and scrape up the browned bits from the bottom of the pot. Let it bubble for 2 minutes.',
        'Return the beef and any juices to the pot. Add the broth, Worcestershire sauce, bay leaves and thyme. Bring to a boil, then cover, turn the heat to low and simmer gently for 1½ hours.',
        'Stir in the potatoes, carrots and celery. Cover and simmer for 45 to 60 minutes more, until the beef and vegetables are tender.',
        'Remove the bay leaves. Stir in the peas and cook for 5 minutes. Taste and add more salt and pepper if needed.',
        'Ladle the stew into bowls and sprinkle with fresh parsley.',
    ],
    notes=[
        'No wine? Use the same amount of beef broth plus 1 teaspoon of red wine vinegar.',
        'For a thicker gravy, mash a few potato pieces against the side of the pot and stir.',
        'Keep leftovers covered in the fridge for up to 3 days, or freeze for up to 3 months.',
    ],
    article='''    <p>There's something about a pot of beef stew bubbling away on the stove that makes the whole house feel warmer. This version keeps things simple: good beef, everyday vegetables and a handful of pantry staples, cooked low and slow until everything is meltingly tender.</p>
    <p>It takes a little time, but most of that time is hands-off. Brown the beef, add the liquid, and let the pot do the work while you get on with your afternoon.</p>
    <h2>Why you'll love this recipe</h2>
    <ul class="ticks">
      <li><strong>One pot.</strong> Everything cooks in a single Dutch oven, so cleanup is easy.</li>
      <li><strong>Rich, savory gravy.</strong> Browned beef, tomato paste and a splash of wine build deep flavor.</li>
      <li><strong>Great for leftovers.</strong> Like most stews, it tastes even better the next day.</li>
      <li><strong>Simple ingredients.</strong> No hard-to-find items, just good, honest cooking.</li>
    </ul>
    <h2>Ingredient notes</h2>
    <ul class="notes-list">
      <li><strong>Beef chuck:</strong> chuck roast has enough marbling to turn tender during a long simmer. Leaner cuts can turn dry and chewy.</li>
      <li><strong>Yukon Gold potatoes:</strong> they hold their shape well but still turn creamy inside.</li>
      <li><strong>Tomato paste:</strong> just two tablespoons add depth and a gentle sweetness to the gravy.</li>
      <li><strong>Red wine:</strong> optional, but it adds a lovely richness. Extra broth works fine too.</li>
    </ul>
    <h2>How to make beef stew</h2>
    <p>Here's a quick overview. You'll find the full ingredient amounts and step-by-step instructions in the recipe card below.</p>
    <ol class="howto">
      <li><strong>Brown the beef.</strong> Dry, season and flour the beef, then sear it in batches so it browns instead of steaming.</li>
      <li><strong>Build the base.</strong> Soften the onion, then add garlic and tomato paste. Loosen the browned bits with wine.</li>
      <li><strong>Simmer.</strong> Add the beef back with broth and herbs, cover, and simmer gently.</li>
      <li><strong>Add the vegetables.</strong> Potatoes, carrots and celery go in later so they don't turn mushy.</li>
      <li><strong>Finish and serve.</strong> Stir in the peas, check the seasoning and top with parsley.</li>
    </ol>
    <div class="tipbox"><strong>Tip:</strong> Don't crowd the pot when browning. If the pieces are packed too closely, they release steam and won't get that deep brown color.</div>
    <h2>Tips for the best stew</h2>
    <ul class="notes-list">
      <li>Keep the simmer gentle. A hard boil can make the beef tough.</li>
      <li>Cut the vegetables into similar-sized pieces so they cook evenly.</li>
      <li>Taste at the end. Broths vary, so you may need a little more salt.</li>
    </ul>
    <h2>Storing and reheating</h2>
    <p>Let the stew cool, then store it in a covered container in the fridge for up to 3 days. Reheat gently on the stove over medium-low heat, adding a splash of broth if it has thickened. You can also freeze it for up to 3 months. The potatoes may soften a little after freezing.</p>
    <h2>Frequently asked questions</h2>
    <div class="faq">
      <details><summary>Can I make this in a slow cooker?</summary><p>Yes. Brown the beef and cook the onion, garlic and tomato paste on the stove first, then move everything to a slow cooker. Cook on low for 7 to 8 hours, adding the peas at the end.</p></details>
      <details><summary>What can I serve with beef stew?</summary><p>Crusty bread, buttered rolls or a simple green salad are all perfect alongside.</p></details>
      <details><summary>Can I use a different cut of beef?</summary><p>Chuck is best, but bottom round or brisket also work. They may need a little longer to become tender.</p></details>
    </div>''',
)

COOKIES = dict(
    slug='chocolate-chip-cookies', name='Classic Chocolate Chip Cookies', cat='Desserts', cat_id='desserts', category='Dessert',
    alt='A stack of golden chocolate chip cookies with melty chocolate on a cooling rack',
    short='Golden edges, soft centers and plenty of melty chocolate in every bite.',
    lede='Crisp golden edges, soft and chewy centers, and pockets of melty chocolate. These are the cookies everyone reaches for first.',
    desc='Classic chocolate chip cookies with crisp golden edges, soft chewy centers and plenty of melty chocolate.',
    prep='PT15M', cook='PT25M', total='PT1H10M', total_txt='1 hr 10 mins', yld='About 26 cookies',
    facts=[('Prep', '15 mins'), ('Chill', '30 mins'), ('Bake', '25 mins'), ('Makes', 'About 26')],
    keywords='chocolate chip cookies, baking, cookies',
    ingredients=[(None, [
        '2¼ cups (280 g) all-purpose flour',
        '1 teaspoon baking soda',
        '¾ teaspoon fine salt',
        '1 cup (226 g) unsalted butter, softened',
        '1 cup (200 g) packed light brown sugar',
        '½ cup (100 g) granulated sugar',
        '1 large egg plus 1 egg yolk, at room temperature',
        '2 teaspoons vanilla extract',
        '1½ cups (255 g) semi-sweet chocolate chips',
        '4 oz (115 g) dark chocolate bar, roughly chopped',
        'Flaky sea salt, for sprinkling (optional)',
    ])],
    steps=[
        'In a medium bowl, whisk together the flour, baking soda and salt. Set aside.',
        'In a large bowl, beat the butter, brown sugar and granulated sugar with a mixer on medium speed for 2 to 3 minutes, until light and creamy.',
        'Beat in the egg and egg yolk, then the vanilla, scraping down the sides of the bowl as needed.',
        'Add the flour mixture and mix on low speed just until no dry streaks remain. Stir in the chocolate chips and chopped chocolate.',
        'Cover the bowl and chill the dough for 30 minutes. Meanwhile, heat the oven to 350°F (175°C) and line two baking sheets with parchment paper.',
        'Scoop the dough into 2-tablespoon balls and place them about 2 inches apart on the baking sheets.',
        'Bake one sheet at a time for 11 to 13 minutes, until the edges are golden and the centers still look slightly soft. Sprinkle with flaky salt, if using.',
        'Let the cookies cool on the baking sheet for 5 minutes, then move them to a wire rack to cool completely.',
    ],
    notes=[
        'Softened butter should hold a fingerprint but not look shiny or greasy.',
        'For even cookies, use a cookie scoop.',
        'Store cooled cookies in an airtight container at room temperature for up to 4 days.',
    ],
    article='''    <p>Every kitchen needs a go-to chocolate chip cookie, and this is ours. A little extra brown sugar keeps the centers soft and chewy, while a mix of chocolate chips and chopped chocolate gives you melty pockets in every bite.</p>
    <p>The dough comes together in one bowl with a hand or stand mixer, and a short rest in the fridge helps the cookies hold their shape in the oven.</p>
    <h2>Why you'll love this recipe</h2>
    <ul class="ticks">
      <li><strong>Chewy and crisp.</strong> Golden edges with soft, tender middles.</li>
      <li><strong>Two kinds of chocolate.</strong> Chips hold their shape, while chopped chocolate melts into puddles.</li>
      <li><strong>Pantry ingredients.</strong> Flour, butter, sugar, eggs and chocolate. That's it.</li>
      <li><strong>Make-ahead friendly.</strong> The dough keeps in the fridge, so warm cookies are never far away.</li>
    </ul>
    <h2>Ingredient notes</h2>
    <ul class="notes-list">
      <li><strong>Butter:</strong> softened, not melted. It should feel cool but give easily when pressed.</li>
      <li><strong>Brown sugar:</strong> the extra molasses keeps the cookies moist and chewy.</li>
      <li><strong>Extra egg yolk:</strong> adds richness and a soft, tender texture.</li>
      <li><strong>Chocolate:</strong> use your favorite. Semi-sweet chips with a dark chocolate bar is a great balance.</li>
    </ul>
    <h2>How to make chocolate chip cookies</h2>
    <p>Here's a quick overview. The full ingredient amounts and step-by-step instructions are in the recipe card below.</p>
    <ol class="howto">
      <li><strong>Mix the dry ingredients.</strong> Whisk the flour, baking soda and salt together.</li>
      <li><strong>Cream the butter and sugar.</strong> Beat until light and creamy, then add the eggs and vanilla.</li>
      <li><strong>Bring it together.</strong> Mix in the flour just until combined, then fold in the chocolate.</li>
      <li><strong>Chill.</strong> A 30-minute rest firms up the dough for thicker cookies.</li>
      <li><strong>Bake.</strong> Pull them out while the centers still look a little soft.</li>
    </ol>
    <div class="tipbox"><strong>Tip:</strong> For bakery-style cookies, press a few extra chocolate pieces onto the top of each dough ball before baking.</div>
    <h2>Tips for perfect cookies</h2>
    <ul class="notes-list">
      <li>Measure flour by spooning it into the cup and leveling it off, or use a kitchen scale.</li>
      <li>Don't overmix once the flour goes in. Stop as soon as it's combined.</li>
      <li>Every oven is different, so check the first batch a minute early.</li>
    </ul>
    <h2>Storing and freezing</h2>
    <p>Keep cooled cookies in an airtight container at room temperature for up to 4 days. To freeze the dough, scoop it into balls, freeze them on a tray, then move them to a freezer bag. Bake from frozen, adding 1 to 2 minutes to the baking time.</p>
    <h2>Frequently asked questions</h2>
    <div class="faq">
      <details><summary>Do I have to chill the dough?</summary><p>It's recommended. Chilling helps the cookies spread less and gives them a thicker, chewier texture.</p></details>
      <details><summary>Can I use melted butter?</summary><p>This recipe is written for softened butter. Melted butter will give a flatter, denser cookie.</p></details>
      <details><summary>Why did my cookies spread too much?</summary><p>The butter may have been too warm, or the dough wasn't chilled. Try chilling the scooped dough balls for 10 more minutes.</p></details>
    </div>''',
)

RECIPES = [STEW, COOKIES]

def write(rel, text):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(text)

write('hearty-beef-stew/index.html', recipe_page(STEW, COOKIES))
write('chocolate-chip-cookies/index.html', recipe_page(COOKIES, STEW))

im = imgs(STEW['slug'])
home = f'''<div class="wrap">
  <section class="feature">
    <a href="{BASE}/{STEW['slug']}/"><img src="{im['hero']}" srcset="{im['hero_s']} 800w, {im['hero']} 1536w" sizes="(max-width: 760px) 100vw, 600px" alt="{html.escape(STEW['alt'])}" width="1536" height="1024" fetchpriority="high"></a>
    <div>
      <span class="kicker">Featured recipe</span>
      <h1>{STEW['name']}</h1>
      <p>{STEW['lede']}</p>
      <a class="btn btn-solid" href="{BASE}/{STEW['slug']}/">Get the recipe</a>
    </div>
  </section>
  <div class="section-title"><h2>Latest recipes</h2><a href="{BASE}/recipes/">View all</a></div>
  <div class="cards">{card(STEW)}{card(COOKIES)}</div>
  <section class="welcome">
    {ICON}
    <div>
      <h2>Welcome to Hearthwell Kitchen</h2>
      <p>We share comforting, everyday recipes with simple ingredients and clear, step-by-step instructions.</p>
      <a href="{BASE}/about/">More about us</a>
    </div>
  </section>
</div>'''
write('index.html', page('Hearthwell Kitchen | Comforting Everyday Recipes', 'Comforting, everyday recipes with simple ingredients and clear, step-by-step instructions.', f'{BASE}/', home, 'home', og_image=im['hero']))

recipes = f'''<div class="wrap">
  <header class="page-head"><h1>Recipes</h1><p>Browse our recipes by category.</p></header>
  <section class="cat-block" id="dinners"><div class="section-title"><h2>Dinners</h2></div><div class="cards">{card(STEW)}</div></section>
  <section class="cat-block" id="desserts"><div class="section-title"><h2>Desserts</h2></div><div class="cards">{card(COOKIES)}</div></section>
</div>'''
write('recipes/index.html', page('Recipes | Hearthwell Kitchen', 'Browse Hearthwell Kitchen recipes: dinners and desserts.', f'{BASE}/recipes/', recipes, 'recipes'))

about = f'''<div class="narrow">
  <header class="page-head"><span class="kicker">About</span><h1>About Hearthwell Kitchen</h1><p>Comforting food, simple steps.</p></header>
  <p>Hearthwell Kitchen shares cozy, everyday recipes made with familiar ingredients. Each recipe has a short introduction, helpful tips and a printable recipe card with clear, step-by-step instructions.</p>
  <div class="demo-box">
    <h2>A demonstration website</h2>
    <p>Hearthwell Kitchen is a demonstration website by <a href="https://lippyroboticslabs.com/">Lippy Tech Labs</a>. It was made to show and test how recipes can be saved from a recipe website into an app.</p>
    <p>The recipes are original examples written for this website. The food photos are created with AI and are for illustration only. There are no advertisements, affiliate links or reviews on this website.</p>
  </div>
  <div class="section-title"><h2>Our recipes</h2><a href="{BASE}/recipes/">View all</a></div>
  <div class="cards">{card(STEW)}{card(COOKIES)}</div>
</div>'''
write('about/index.html', page('About | Hearthwell Kitchen', 'About Hearthwell Kitchen, a demonstration recipe website by Lippy Tech Labs.', f'{BASE}/about/', about, 'about'))
print('built', 'final images' if FINAL else 'placeholders')
