"""Static site generator for the portfolio."""

from pathlib import Path
import html
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))

from content import (  # noqa: E402
    EMAIL,
    EXPERIENCE,
    EXPERIENCE_HIGHLIGHTS,
    GITHUB,
    LINKEDIN,
    NAME,
    NOTE_PREVIEWS,
    NOTES,
    PROJECTS,
    RENEWGRID_WORKFLOW,
    RESUME,
    SITE,
    SKILLS,
)

DIST = ROOT / 'dist'

NAV = [
    ('Work', '/work/'),
    ('Experience', '/about/'),
    ('Dev Lab', '/lab/'),
    ('Notes', '/notes/'),
]

NOTE_CTAS = {
    'button-to-database': ('/lab/#api', 'Follow a request in the lab'),
    'layers': ('/work/renewgrid/#part-1', 'See the RenewGrid architecture'),
    'state-transitions': ('/lab/#workflow', 'Try a pickup transition'),
    'typed-testing': ('/lab/#testing', 'Run the calculator checks'),
}

CASE_LAB_CTAS = {
    'renewgrid': ('/lab/#workflow', 'Try the pickup workflow'),
    'typescript-suite': ('/lab/#calculator', 'Try the calculator'),
}


def e(value):
    return html.escape(str(value), quote=True)


def btn(href, text, variant=''):
    download_attr = ' download' if href == RESUME else ''
    variant_class = f' {variant}' if variant else ''
    return f'<a class="btn{variant_class}" href="{e(href)}"{download_attr}>{e(text)}</a>'


def contact():
    return (
        '<section class="end wrap" id="contact">\n'
        '      <div class="contact">\n'
        '        <div><h2>Get in touch</h2>'
        '<p>Based in Malegaon, India. Open to software engineering roles.</p></div>\n'
        '        <div class="contact-links">'
        f'<a class="btn coral" href="mailto:{e(EMAIL)}">Email me</a>'
        f'<a class="textlink" href="{e(LINKEDIN)}">LinkedIn</a>'
        f'<a class="textlink" href="{e(GITHUB)}">GitHub</a>'
        '</div>\n'
        '      </div>\n'
        '      <div class="end-links">'
        '<a class="textlink" href="/site/">How this site works</a>'
        '<a class="textlink" href="#main">Back to top</a>'
        '</div>\n'
        '    </section>'
    )


def nav_current(path, url):
    if path == url:
        return ' aria-current="page"'
    if path.startswith(url) and url != '/':
        return ' aria-current="true"'
    return ''


def layout(path, title, desc, body, body_class='inner-page', case=False, og='home'):
    links = ''.join(
        f'<a href="{url}"{nav_current(path, url)}>{name}</a>'
        for name, url in NAV
    )
    full_title = f'{title} | {NAME}' if title else f'{NAME} | Full-Stack Software Engineer'
    lab_script = '<script type="module" src="/assets/lab.js"></script>' if path == '/lab/' else ''
    progress_bar = '<div class="progress" aria-hidden="true"><span></span></div>' if case else ''

    return (
        '<!doctype html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'  <title>{e(full_title)}</title><meta name="description" content="{e(desc)}">\n'
        f'  <meta name="theme-color" content="#F6F7FB"><link rel="canonical" href="{SITE}{path}">\n'
        f'  <meta property="og:type" content="website"><meta property="og:title" content="{e(full_title)}">\n'
        f'  <meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}{path}">\n'
        f'  <meta property="og:image" content="{SITE}/og/{og}.png"><meta property="og:image:width" content="1200">\n'
        '  <meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'
        '  <link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/styles.css">\n'
        '  <link rel="preload" href="/assets/fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>\n'
        f'  <script type="module" src="/assets/main.js"></script>{lab_script}\n'
        '</head>\n'
        f'<body class="{body_class}">\n'
        '  <a class="skip" href="#main">Skip to content</a>\n'
        '  <header class="header">\n'
        '    <div class="wrap navrow">\n'
        '      <a class="brand" href="/" aria-label="SK Sameena Kausar, home">'
        '<span class="logo" aria-hidden="true">SK</span> Sameena Kausar</a>\n'
        f'      <nav class="navlinks" aria-label="Main navigation">{links}</nav>\n'
        f'      <div class="navtools"><a class="btn secondary" href="{RESUME}" download>Résumé</a></div>\n'
        '      <details class="mobile"><summary>Menu</summary>'
        f'<nav aria-label="Mobile navigation">{links}\n'
        f'        <a href="{RESUME}" download>Résumé</a></nav></details>\n'
        '    </div>\n'
        '  </header>\n'
        f'  {progress_bar}<main id="main" tabindex="-1">{body}</main>\n'
        '  <dialog class="lightbox" id="lightbox" aria-labelledby="lightbox-title">\n'
        '    <div class="dialoghead"><h2 id="lightbox-title">Architecture diagram</h2>'
        '<button class="iconbtn" type="button" data-close>Close</button></div>\n'
        '    <div id="lightbox-content"></div>\n'
        '  </dialog>\n'
        '</body>\n'
        '</html>'
    )


def calculator_capture():
    return (
        '<figure class="project-capture capture-calculator">\n'
        '      <img src="/assets/projects/calculator.webp" '
        'alt="The original TypeScript calculator after evaluating 12 multiplied by 3." '
        'width="920" height="740" loading="lazy" decoding="async">\n'
        '      <figcaption>Original calculator · local capture</figcaption>\n'
        '    </figure>'
    )


def renewgrid_journey(detailed=False):
    steps = ''.join(
        f'<li><strong>{e(stage)}</strong><span>{e(detail)}</span></li>'
        if detailed
        else f'<li><strong>{e(stage)}</strong></li>'
        for stage, detail in RENEWGRID_WORKFLOW
    )
    return (
        '<figure class="journey">\n'
        f'      <figcaption>RenewGrid pickup workflow</figcaption><ol role="list">{steps}</ol>\n'
        '    </figure>'
    )


def project_flow_figure(visual):
    if visual == 'books':
        caption = 'Book order workflow'
        steps = ['List a book', 'Place an order', 'Record shipping']
    else:
        caption = 'Pickup coordination'
        steps = ['Request pickup', 'Approve and assign', 'Update bin status']
    items = ''.join(f'<li>{e(step)}</li>' for step in steps)
    return (
        f'<figure class="project-flow project-flow-{visual}">\n'
        f'      <figcaption>{e(caption)}</figcaption><ol role="list">{items}</ol>\n'
        '    </figure>'
    )


def project_media(project):
    visual = project['visual']
    if visual == 'renewgrid':
        return renewgrid_journey(detailed=False)
    if visual == 'typescript':
        return calculator_capture()
    return project_flow_figure(visual)


def tags(project):
    items = ''.join(f'<li class="tag">{e(t)}</li>' for t in project['stack'])
    return f'<ul class="tags" role="list" aria-label="Technologies">{items}</ul>'


def project_card(project):
    slug = project['slug']
    name = project['name']
    return (
        f'<article class="project project-{slug}" id="project-{slug}" data-category="{e(project["category"])}">\n'
        f'      <div class="project-media" data-spotlight>{project_media(project)}</div>'
        '<div class="project-body">\n'
        f'        <p class="eyebrow">{e(project["category"])}</p><h3>{e(name)}</h3>\n'
        f'        <p>{e(project["description"])}</p>\n'
        f'        {tags(project)}\n'
        '        <div class="project-links">\n'
        f'          <a class="textlink project-open" href="/work/{slug}/" aria-label="Read case study for {e(name)}">Read case study</a>\n'
        f'          <a class="textlink muted" href="{e(project["repo"])}" aria-label="View the {e(name)} source code">Source code</a>\n'
        '        </div>\n'
        '      </div>\n'
        '    </article>'
    )


def project_collection():
    categories = ['All', 'Full-stack', 'Frontend & testing', 'Backend & data']
    buttons = ''.join(
        f'<button class="filter" type="button" data-filter="{e(cat)}" aria-pressed="{str(i == 0).lower()}">{e(cat)}</button>'
        for i, cat in enumerate(categories)
    )
    cards = ''.join(project_card(p) for p in PROJECTS)
    return (
        f'<div class="filterbar" role="group" aria-label="Filter projects" hidden>{buttons}\n'
        '      <span class="sr" data-filter-status role="status"></span></div>\n'
        f'      <div class="project-grid">{cards}</div>'
    )


def workspace():
    return (
        '<section class="workspace" aria-labelledby="workspace-title" data-spotlight>\n'
        '        <div class="workspace-header">\n'
        '          <h2 id="workspace-title">Follow a request</h2>\n'
        '          <span>Interactive example</span>\n'
        '        </div>\n'
        '        <div class="workspace-body">\n'
        '        <div class="tabs" role="tablist" aria-label="Application layers" hidden>'
        '<button class="tab" type="button" role="tab" id="tab-ui" aria-controls="workspace-panel" aria-selected="true" tabindex="0" data-ws="ui">UI</button>'
        '<button class="tab" type="button" role="tab" id="tab-api" aria-controls="workspace-panel" aria-selected="false" tabindex="-1" data-ws="api">API</button>'
        '<button class="tab" type="button" role="tab" id="tab-data" aria-controls="workspace-panel" aria-selected="false" tabindex="-1" data-ws="data">Database</button>'
        '<button class="tab" type="button" role="tab" id="tab-tests" aria-controls="workspace-panel" aria-selected="false" tabindex="-1" data-ws="tests">Testing</button>'
        '</div>\n'
        '        <div id="workspace-panel" role="tabpanel" aria-labelledby="tab-ui" tabindex="0">\n'
        '          <h3>From interface to database</h3><p>See how a pickup request moves through an application.</p>\n'
        '          <div class="flow"><span class="node">React UI</span><b aria-hidden="true">→</b>'
        '<span class="node">FastAPI</span><b aria-hidden="true">→</b><span class="node">PostgreSQL</span></div>\n'
        '          <div class="terminal">User submits a request\nAPI validates the input\nDatabase records the result</div>\n'
        '        </div>\n'
        '        <div class="workspace-actions" hidden>'
        '<button class="btn" id="run-workspace" type="button">Run layer demo</button>\n'
        '          <p class="ws-status" id="ws-status" role="status"></p></div>\n'
        '        </div>\n'
        '      </section>'
    )


def experience_list(compact=False):
    employers = []
    for i, (date, role, org, full_desc) in enumerate(EXPERIENCE):
        company, _, location = org.partition(' · ')
        desc = EXPERIENCE_HIGHLIGHTS[i] if compact else full_desc
        entry = (date, role, desc)
        if employers and employers[-1]['company'] == company:
            employers[-1]['roles'].append(entry)
        else:
            employers.append({'company': company, 'location': location, 'roles': [entry]})

    items = []
    for group in employers:
        multi_class = ' experience-employer-multiple' if len(group['roles']) > 1 else ''
        roles_html = ''.join(
            '<li class="experience-row">\n'
            f'              <p class="experience-date">{e(date)}</p><h4>{e(role)}</h4><p>{e(desc)}</p>\n'
            '            </li>'
            for date, role, desc in group['roles']
        )
        items.append(
            f'<li class="experience-employer{multi_class}">\n'
            f'          <div class="experience-company"><h3>{e(group["company"])}</h3><p>{e(group["location"])}</p></div>\n'
            f'          <ol class="experience-roles" role="list">{roles_html}</ol>\n'
            '        </li>'
        )
    return f'<ol class="experience-list" role="list">{"".join(items)}</ol>'


def skills_band():
    groups = []
    for category, raw_items in SKILLS:
        lis = ''.join(f'<li>{e(item)}</li>' for item in raw_items.split(' · '))
        groups.append(
            f'<div class="skill-group"><dt>{e(category)}</dt>\n'
            f'          <dd><ul class="skill-list" role="list">{lis}</ul></dd></div>'
        )
    return (
        '<div class="skills-band"><section class="section wrap" id="skills">\n'
        '      <div class="head"><div><h2>Technical skills</h2></div></div>'
        f'<dl class="skills">{"".join(groups)}</dl>\n'
        '    </section></div>'
    )


def note_visual(slug):
    _, steps = NOTE_PREVIEWS[slug]
    items = ''.join(f'<li>{e(step)}</li>' for step in steps)
    return f'<div class="note-visual note-{slug}" aria-hidden="true"><ol>{items}</ol></div>'


def notes_list(heading_tag='h3'):
    cards = []
    for slug, _, cat, _ in NOTES:
        short_title, _ = NOTE_PREVIEWS[slug]
        cards.append(
            '<li class="note-card">\n'
            f'          <a href="/notes/{slug}/">{note_visual(slug)}\n'
            f'            <div class="note-card-body"><p class="eyebrow">{e(cat)}</p>\n'
            f'              <{heading_tag}>{e(short_title)}</{heading_tag}></div>\n'
            '          </a>\n'
            '        </li>'
        )
    return f'<ul class="note-list" role="list">{"".join(cards)}</ul>'


def write(path, html_text):
    out_file = DIST / ('index.html' if path == '/' else path.strip('/') + '/index.html')
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html_text, encoding='utf-8')


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / 'public', DIST)

    hero = (
        '<section class="hero">\n'
        '      <div class="wrap hero-grid">\n'
        '        <div class="hero-copy">\n'
        '          <p class="hero-role">Full-Stack Software Engineer</p>\n'
        '          <h1>Sameena <span>Kausar</span></h1>\n'
        '          <p class="lede">I build web apps and automate workflows, from e-waste pickups to healthcare reminders.</p>\n'
        f'          <div class="actions"><a class="btn coral" href="#work">View projects</a>'
        f'<a class="btn secondary" href="{RESUME}" download>Download résumé</a></div>\n'
        '        </div>\n'
        f'        {workspace()}\n'
        '      </div>\n'
        '    </section>'
    )

    work_section = (
        '\n      <section class="section wrap" id="work">'
        '<div class="head"><div><h2>Selected work</h2></div><a class="textlink" href="/work/">Browse all projects</a></div>'
        f'{project_collection()}</section>'
    )

    exp_section = (
        '\n      <section class="section wrap" id="experience">\n'
        '      <div class="head"><div><h2>Experience</h2></div><a class="textlink" href="/about/#experience">View full experience</a></div>'
        f'{experience_list(compact=True)}\n'
        '    </section>'
    )

    lab_banner = (
        '\n      <section class="section wrap" id="dev-lab">\n'
        '      <div class="lab-banner">\n'
        '        <div><h2>Dev Lab</h2><p>Try a workflow or run real calculator code.</p>'
        '<a class="btn coral" href="/lab/">Explore the Dev Lab</a></div>\n'
        '        <ul role="list">\n'
        '          <li><a class="textlink" href="/lab/#workflow">Try the pickup workflow</a></li>\n'
        '          <li><a class="textlink" href="/lab/#api">Follow an API request</a></li>\n'
        '          <li><a class="textlink" href="/lab/#testing">Run calculator tests</a></li>\n'
        '        </ul>\n'
        '      </div>\n'
        '    </section>'
    )

    notes_section = (
        '\n      <section class="section wrap" id="notes">'
        '<div class="head"><div><h2>Engineering notes</h2></div><a class="textlink" href="/notes/">Browse all notes</a></div>'
        f'{notes_list("h3")}</section>'
    )

    home_body = hero + work_section + exp_section + '\n    ' + skills_band() + lab_banner + notes_section + '\n      ' + contact()
    write(
        '/',
        layout(
            '/',
            '',
            'Sameena Kausar is a full-stack software engineer. Explore her projects, software engineering experience, and interactive developer lab.',
            home_body,
            body_class='home-page',
        ),
    )

    work_body = (
        '<section class="intro section-masthead"><div class="wrap"><h1>Projects</h1>'
        '<p class="lede">Four applications I built, with case studies about how they work and links to the source.</p></div></section>'
        f'<section class="collection wrap">{project_collection()}</section>'
        + contact()
    )
    write('/work/', layout('/work/', 'Projects', 'Explore four software projects and their engineering decisions.', work_body))

    for idx, p in enumerate(PROJECTS):
        slug = p['slug']
        path = f'/work/{slug}/'
        next_project = PROJECTS[(idx + 1) % len(PROJECTS)]

        meta_items = [f'<div><dt>My role</dt><dd>{e(p["role"])}</dd></div>']
        if slug == 'renewgrid':
            meta_items.append('<div><dt>Context</dt><dd>Noorisys internship</dd></div>')
        if p.get('period') and p['period'] != 'Prior project':
            meta_items.append(f'<div><dt>Period</dt><dd>{e(p["period"])}</dd></div>')
        meta_html = '<dl class="case-meta">' + '\n        '.join(meta_items) + '</dl>'

        cta_html = btn(p['repo'], 'View source on GitHub')
        if slug in CASE_LAB_CTAS:
            lab_href, lab_label = CASE_LAB_CTAS[slug]
            cta_html += btn(lab_href, lab_label, 'secondary')

        if p['visual'] == 'renewgrid':
            summary_visual = renewgrid_journey(detailed=True)
        elif p['visual'] == 'typescript':
            summary_visual = calculator_capture()
        else:
            summary_visual = project_flow_figure(p['visual'])

        toc_links = ''.join(f'<a href="#part-{i}">{e(k)}</a>' for i, (k, _) in enumerate(p['sections']))
        flow_items = ''.join(f'<li>{e(step)}</li>' for step in p['flow'])
        diagram_block = (
            '<div class="case-visual"><figure class="system-diagram" data-diagram-content>\n'
            f'      <figcaption>Application architecture</figcaption><ol role="list">{flow_items}</ol>\n'
            '    </figure>\n'
            '              <button class="diagram-btn textlink" data-diagram type="button" hidden>Enlarge architecture diagram</button>\n'
            '            </div>'
        )

        intro_sections = []
        for i, (k, v) in enumerate(p['sections'][:2]):
            extra = diagram_block if i == 1 else ''
            intro_sections.append(f'<section id="part-{i}"><h2>{e(k)}</h2><p>{e(v)}</p>{extra}</section>')

        evidence_block = ''
        if slug == 'renewgrid':
            evidence_block = (
                '<section class="case-evidence"><h2>Interface evidence</h2>'
                '<figure class="project-capture capture-renewgrid">\n'
                '      <img src="/assets/projects/renewgrid.webp" '
                'alt="RenewGrid sign-in role selector showing User, Recycler, Collector, and Admin." '
                'width="480" height="210" loading="lazy" decoding="async">\n'
                '      <figcaption>RenewGrid role selector · local frontend capture</figcaption>\n'
                '    </figure></section>'
            )

        disclosures = ''.join(
            f'<details class="case-disclosure" id="part-{i}">\n'
            f'              <summary><h2>{e(k)}</h2></summary><div class="disclosure-body"><p>{e(v)}</p></div>\n'
            '            </details>'
            for i, (k, v) in enumerate(p['sections'][2:], start=2)
        )

        case_body = (
            '<section class="case-intro wrap">\n'
            f'      <p class="breadcrumb"><a class="textlink" href="/work/#project-{slug}">Work</a> <span aria-hidden="true">/</span> <span>Case study</span></p>\n'
            f'      <div class="case-summary"><div><h1>{e(p["name"])}</h1><p class="lede">{e(p["description"])}</p>\n'
            f'      {meta_html}\n'
            f'      {tags(p)}\n'
            f'      <div class="actions">{cta_html}</div>\n'
            f'    </div>{summary_visual}</div>\n'
            '    </section>\n'
            '    <div class="section wrap case-grid">\n'
            '      <aside class="case-sidebar">\n'
            f'        <section class="case-role"><h2>What I built</h2><p>{e(p["contribution"])}</p></section>\n'
            '        <details class="toc-menu" open><summary>On this page</summary>\n'
            f'          <nav class="toc" aria-label="Case study sections">{toc_links}</nav>\n'
            '        </details>\n'
            '      </aside>\n'
            f'      <article class="article">{"".join(intro_sections)}{evidence_block}\n'
            f'        <div class="case-details"><h2>Implementation details</h2>{disclosures}</div>\n'
            f'        <div class="case-next"><p class="eyebrow">Next project</p><a class="textlink" href="/work/{next_project["slug"]}/">{e(next_project["name"])}</a></div>\n'
            f'        <div class="actions"><a class="textlink" href="/work/#project-{slug}">Back to projects</a></div>\n'
            '      </article>\n'
            '    </div>'
            + contact()
        )
        write(path, layout(path, p['name'], p['description'], case_body, case=True, og=slug))

    about_body = (
        '<section class="intro section-masthead"><div class="wrap"><h1>Experience</h1>'
        '<p class="lede">Four internships covering full-stack development, healthcare workflows, automation, and testing.</p></div></section>'
        '<section class="section wrap" id="experience">\n'
        f'      <div class="head"><div><h2>Internships</h2></div></div>{experience_list(compact=False)}\n'
        '    </section>\n'
        f'    {skills_band()}'
        '<section class="section wrap"><div class="grid">\n'
        '  <div class="panel"><h2>Education</h2>\n'
        '    <p><strong>Master of Computer Applications (MCA)</strong><br>Savitribai Phule Pune University · 2024–2026</p>\n'
        '    <p><strong>B.Sc. Computer Science</strong><br>Savitribai Phule Pune University · 2021–2024</p></div>\n'
        '  <div class="panel"><h2>Selected credentials</h2>\n'
        '    <p>Web Technology — SWAYAM<br>Ethical Hacking — NPTEL<br>Backend Web Development — DevTown<br>Python Programming — GUVI</p></div>\n'
        '</div></section>'
        + contact()
    )
    write('/about/', layout('/about/', 'Experience', 'Internships, education, technical skills, and selected credentials.', about_body))

    notes_body = (
        '<section class="notes-hero section-masthead"><div class="wrap">\n'
        '  <h1>Engineering notes</h1><p class="lede">Short explanations from the projects and demos.</p>\n'
        '</div></section>'
        f'<section class="collection wrap notes-collection">{notes_list("h2")}</section>'
        + contact()
    )
    write('/notes/', layout('/notes/', 'Engineering notes', 'Technical explanations grounded in the project implementations.', notes_body))

    for slug, title, cat, parts in NOTES:
        path = f'/notes/{slug}/'
        short_title, _ = NOTE_PREVIEWS[slug]
        sections_html = ''.join(f'<section><h2>{e(k)}</h2><p>{e(v)}</p></section>' for k, v in parts)
        cta_href, cta_label = NOTE_CTAS[slug]
        note_body = (
            '<section class="intro wrap note-intro">\n'
            f'      <div><p class="breadcrumb"><a class="textlink" href="/notes/">Notes</a> <span aria-hidden="true">/</span> {e(cat)}</p>\n'
            f'        <h1>{e(short_title)}</h1></div>\n'
            f'      {note_visual(slug)}\n'
            '    </section>'
            f'<div class="collection wrap"><article class="article narrow">{sections_html}\n'
            f'      <div class="actions"><a class="textlink" href="{cta_href}">{e(cta_label)}</a>'
            '<a class="textlink" href="/notes/">All notes</a></div></article></div>'
            + contact()
        )
        write(path, layout(path, title, parts[0][1], note_body, case=True))

    site_body = (
        '<section class="intro section-masthead"><div class="wrap"><h1>How this site works</h1>'
        '<p class="lede">A static portfolio with browser-side demonstrations.</p></div></section>'
        '<div class="collection wrap"><article class="article narrow prose-panel">\n'
        '  <section><h2>Architecture</h2><p>A dependency-free Python build generates static HTML from reusable layouts and structured case-study content. '
        'CSS handles layout and motion, and native ES modules power interactive components without an application server or client framework.</p></section>\n'
        '  <section><h2>Hosting and privacy</h2><p>The site is deployed to GitHub Pages. The Dev Lab uses local sample data and makes no backend requests. '
        'The site has no visitor accounts, analytics, or tracking. The public résumé includes contact details shared for engineering opportunities.</p></section>\n'
        '  <section><h2>Motion and accessibility</h2><p>The site uses short transitions and respects your system’s reduced-motion preference. '
        'Pages and navigation work without JavaScript. The Lab needs JavaScript to run its interactive demos.</p></section>\n'
        '  <section><h2>Project demos</h2><p>Case studies describe the architecture implemented in each repository. '
        'The calculator executes compiled logic from the TypeScript project, while the API, database, and workflow panels run local browser simulations.</p></section>\n'
        '</article></div>'
        + contact()
    )
    write('/site/', layout('/site/', 'How this site works', 'How the portfolio is built and hosted.', site_body))

    lab_index_links = [
        ('#api', 'API requests'),
        ('#database', 'Database'),
        ('#workflow', 'Pickup workflow'),
        ('#calculator', 'Calculator'),
        ('#testing', 'Tests'),
        ('#expense', 'Expenses'),
        ('#contacts', 'Contacts'),
        ('#game', 'Guessing game'),
        ('#layers', 'Application layers'),
    ]
    lab_index = (
        '<nav class="wrap lab-index" aria-label="Dev Lab exercises"><ul role="list">'
        + ''.join(f'<li><a class="textlink" href="{href}">{label_text}</a></li>' for href, label_text in lab_index_links)
        + '</ul></nav>'
    )
    lab_markup = (ROOT / 'src/lab.html').read_text(encoding='utf-8').strip()
    lab_body = (
        '<section class="intro section-masthead"><div class="wrap"><h1>Dev Lab</h1>'
        '<p class="lede">Explore a request, change a pickup’s state, or run project code. The exercises run in your browser.</p></div></section>'
        + lab_index
        + lab_markup
        + '\n<section class="section wrap" id="layers"><div class="head"><div><h2>How an application handles a request</h2></div></div>'
        + workspace()
        + '</section>'
        + contact()
    )
    write('/lab/', layout('/lab/', 'Dev Lab', 'Interactive browser demos about APIs, databases, workflows, and testing.', lab_body))

    not_found_body = (
        '<section class="intro section-masthead"><div class="wrap"><h1>Page not found</h1>'
        '<p class="lede">The page you requested may have moved.</p></div></section>'
        '<div class="wrap end recovery-links">'
        '<a class="btn" href="/">Return home</a>'
        '<a class="textlink" href="/work/">Browse projects</a>'
        '<a class="textlink" href="/lab/">Explore the Dev Lab</a>'
        '</div>'
    )
    (DIST / '404.html').write_text(
        layout('/404.html', 'Page not found', 'Return to the portfolio home.', not_found_body),
        encoding='utf-8',
    )

    paths = (
        ['/', '/work/', '/about/', '/lab/', '/notes/', '/site/']
        + [f"/work/{p['slug']}/" for p in PROJECTS]
        + [f'/notes/{n[0]}/' for n in NOTES]
    )
    sitemap_urls = ''.join(f'<url><loc>{SITE}{p}</loc></url>' for p in paths)
    (DIST / 'sitemap.xml').write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sitemap_urls}</urlset>',
        encoding='utf-8',
    )
    (DIST / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')
    (DIST / '.nojekyll').touch()
    print(f'Built {len(paths)} content pages + 404 in {DIST}')


if __name__ == '__main__':
    build()
