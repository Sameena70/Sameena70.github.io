const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

function syncMotionPreference() {
  document.documentElement.dataset.motion = reducedMotion.matches ? 'off' : 'on';
}

syncMotionPreference();
reducedMotion.addEventListener('change', syncMotionPreference);

const mobileMenu = document.querySelector('.mobile');
mobileMenu.querySelectorAll('nav a').forEach(link => {
  link.addEventListener('click', () => { mobileMenu.open = false; });
});
mobileMenu.addEventListener('keydown', event => {
  if (event.key === 'Escape' && mobileMenu.open) {
    mobileMenu.open = false;
    mobileMenu.querySelector('summary').focus();
  }
});
document.addEventListener('pointerdown', event => {
  if (mobileMenu.open && !mobileMenu.contains(event.target)) mobileMenu.open = false;
});

const filterBar = document.querySelector('.filterbar');
if (filterBar) {
  const filters = [...filterBar.querySelectorAll('[data-filter]')];
  const projects = document.querySelectorAll('[data-category]');
  const message = filterBar.querySelector('[data-filter-status]');

  filters.forEach(filter => {
    filter.addEventListener('click', () => {
      const category = filter.dataset.filter;
      filters.forEach(button => button.setAttribute('aria-pressed', String(button === filter)));
      let matches = 0;
      projects.forEach(project => {
        const wasHidden = project.hidden;
        project.hidden = category !== 'All' && category !== project.dataset.category;
        if (project.hidden) return;
        matches++;
        if (wasHidden && !reducedMotion.matches) {
          project.animate?.([{ opacity: .6 }, { opacity: 1 }], { duration: 180, easing: 'ease-out' });
        }
      });
      message.textContent = matches === 1 ? '1 project shown.' : `${matches} projects shown.`;
    });
  });
  filterBar.hidden = false;
}

const lightbox = document.querySelector('#lightbox');
const diagramButtons = document.querySelectorAll('[data-diagram]');
if (diagramButtons.length) {
  const contents = lightbox.querySelector('#lightbox-content');
  let trigger;
  lightbox.addEventListener('close', () => trigger?.focus({ preventScroll: true }));
  lightbox.querySelector('[data-close]').addEventListener('click', () => lightbox.close());
  lightbox.addEventListener('click', event => {
    if (event.target !== lightbox) return;
    const { left, right, top, bottom } = lightbox.getBoundingClientRect();
    if (event.clientX < left || event.clientX > right || event.clientY < top || event.clientY > bottom) {
      lightbox.close();
    }
  });

  diagramButtons.forEach(button => {
    const diagram = button.closest('.case-visual').querySelector('[data-diagram-content]');
    button.addEventListener('click', () => {
      trigger = button;
      contents.replaceChildren(diagram.cloneNode(true));
      lightbox.showModal();
    });
    button.hidden = false;
  });
}

const caseMenu = document.querySelector('.toc-menu');
if (caseMenu) {
  const narrow = matchMedia('(max-width: 760px)');
  function syncCaseMenu() { caseMenu.open = !narrow.matches; }
  syncCaseMenu();
  narrow.addEventListener('change', syncCaseMenu);

  const disclosures = document.querySelectorAll('.case-disclosure');
  const inFlight = new WeakMap();
  function settleDisclosure(details, open) {
    const transition = inFlight.get(details);
    inFlight.delete(details);
    if (!open && details.querySelector('.disclosure-body').contains(document.activeElement)) {
      details.querySelector('summary').focus({ preventScroll: true });
    }
    details.open = open;
    delete details.dataset.disclosureMotion;
    transition?.animation.cancel();
  }

  disclosures.forEach(details => {
    const body = details.querySelector('.disclosure-body');
    details.querySelector('summary').addEventListener('click', event => {
      if (reducedMotion.matches || !body.animate) return;
      event.preventDefault();
      const previous = inFlight.get(details);
      const opening = previous ? !previous.opening : !details.open;
      const height = details.open ? body.getBoundingClientRect().height : 0;
      previous?.animation.cancel();
      details.open = true;
      details.dataset.disclosureMotion = opening ? 'opening' : 'closing';
      // Measure the natural height after cancelling a previous, partially completed animation.
      const targetHeight = opening ? body.getBoundingClientRect().height : 0;
      const animation = body.animate(
        [{ height: height + 'px' }, { height: targetHeight + 'px' }],
        { duration: 215, easing: 'cubic-bezier(.22, .75, .24, 1)', fill: 'both' },
      );
      inFlight.set(details, { animation, opening });
      animation.onfinish = () => {
        if (inFlight.get(details)?.animation === animation) settleDisclosure(details, opening);
      };
    });
  });

  function revealSection(hash) {
    const section = document.getElementById(hash.slice(1));
    if (!section?.classList.contains('case-disclosure')) return;
    settleDisclosure(section, true);
    return section;
  }
  caseMenu.addEventListener('click', event => {
    const link = event.target.closest('.toc a');
    if (link) revealSection(link.hash);
  });
  reducedMotion.addEventListener('change', () => {
    if (!reducedMotion.matches) return;
    disclosures.forEach(details => {
      const transition = inFlight.get(details);
      if (transition) settleDisclosure(details, transition.opening);
    });
  });
  const initialHash = location.hash;
  const initialSection = revealSection(initialHash);
  if (initialSection && performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') {
    requestAnimationFrame(() => {
      if (location.hash === initialHash) {
        initialSection.scrollIntoView({ block: 'start', behavior: 'instant' });
      }
    });
  }
  window.addEventListener('hashchange', () => {
    revealSection(location.hash)?.scrollIntoView({ block: 'start', behavior: 'instant' });
  });
}

if (!reducedMotion.matches && 'IntersectionObserver' in window) {
  const enter = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.intersectionRatio < .12) return;
      if (!reducedMotion.matches) entry.target.classList.add('entered');
      enter.unobserve(entry.target);
    });
  }, { rootMargin: '0px 0px -54px', threshold: .12 });
  document.querySelectorAll([
    '.home-page :is(#work, #experience, #notes) > .head',
    '.project', '#experience .experience-employer',
    '.note-card',
  ].join(',')).forEach(element => enter.observe(element));

  const diagrams = document.querySelectorAll('.project .journey');
  const trace = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.intersectionRatio < .42) return;
      if (!reducedMotion.matches) entry.target.classList.add('is-traced', 'is-tracing');
      trace.unobserve(entry.target);
    });
  }, { threshold: .42 });
  diagrams.forEach(diagram => {
    diagram.addEventListener('animationend', event => {
      if (event.animationName === 'mark-journey' && event.target.matches('li:last-child')) {
        diagram.classList.remove('is-tracing');
      }
    });
    trace.observe(diagram);
  });
  reducedMotion.addEventListener('change', () => {
    if (reducedMotion.matches) diagrams.forEach(diagram => diagram.classList.remove('is-tracing'));
  });
}

const spotlightSurfaces = document.querySelectorAll('[data-spotlight]');
if (spotlightSurfaces.length) {
  const finePointer = matchMedia('(any-hover: hover) and (any-pointer: fine)');
  let frame = 0;
  let activeSurface;
  let pointerX = 0;
  let pointerY = 0;

  function clearSpotlight() {
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
    activeSurface?.removeAttribute('data-pointer-active');
    activeSurface = undefined;
  }

  function followPointer(event) {
    if (reducedMotion.matches || !finePointer.matches || event.pointerType !== 'mouse') return;
    if (activeSurface !== event.currentTarget) clearSpotlight();
    activeSurface = event.currentTarget;
    pointerX = event.clientX;
    pointerY = event.clientY;
    if (frame) return;
    frame = requestAnimationFrame(() => {
      frame = 0;
      const { left, top, width, height } = activeSurface.getBoundingClientRect();
      if (!width || !height) return;
      const x = Math.min(1, Math.max(0, (pointerX - left) / width));
      const y = Math.min(1, Math.max(0, (pointerY - top) / height));
      activeSurface.style.setProperty('--spot-x', x * 100 + '%');
      activeSurface.style.setProperty('--spot-y', y * 100 + '%');
      if (activeSurface.closest('.project-typescript-suite')) {
        activeSurface.style.setProperty('--art-x', (x - .5) * 10 + 'px');
        activeSurface.style.setProperty('--art-y', (y - .5) * 8 + 'px');
      }
      activeSurface.setAttribute('data-pointer-active', '');
    });
  }

  spotlightSurfaces.forEach(surface => {
    surface.addEventListener('pointerenter', followPointer, { passive: true });
    surface.addEventListener('pointermove', followPointer, { passive: true });
    surface.addEventListener('pointerleave', clearSpotlight);
    surface.addEventListener('pointercancel', clearSpotlight);
  });
  reducedMotion.addEventListener('change', clearSpotlight);
  finePointer.addEventListener('change', clearSpotlight);
  window.addEventListener('blur', clearSpotlight);
}

const workspace = document.querySelector('#workspace-panel');
if (workspace) {
  const layers = {
    ui: {
      title: 'From interface to database',
      description: 'Follow what happens when someone submits a request.',
      nodes: ['React UI', 'FastAPI', 'PostgreSQL'],
      example: 'User submits a request\nAPI validates the input\nDatabase records the result',
    },
    api: {
      title: 'A request has a contract',
      description: 'A route receives input and delegates business rules.',
      nodes: ['Request', 'Router', 'Service'],
      example: 'POST /demo/pickups\nContent-Type: application/json\n{ "status": "PENDING" }',
    },
    data: {
      title: 'Records share relationships',
      description: 'A pickup references the user who requested it and the entries in its history.',
      nodes: ['users', 'pickup_requests', 'history'],
      example: 'users.id → pickup_requests.user_id\npickup_requests.id → pickup_status_history.pickup_id',
    },
    tests: {
      title: 'Test behavior with repeatable inputs',
      description: 'Isolated logic can be checked without rendering an interface.',
      nodes: ['Arrange', 'Act', 'Assert'],
      example: 'compute(12, 3, "/") → 4\ncompute(12, 0, "/") → error\nRun the sample checks in the testing playground.',
    },
  };
  const tabs = [...document.querySelectorAll('[data-ws]')];
  const runButton = document.querySelector('#run-workspace');
  const status = document.querySelector('#ws-status');
  let run = 0;

  function selectTab(tab) {
    run++;
    tabs.forEach(button => {
      button.setAttribute('aria-selected', String(button === tab));
      button.tabIndex = button === tab ? 0 : -1;
    });
    workspace.setAttribute('aria-labelledby', tab.id);
    const layer = layers[tab.dataset.ws];

    const title = document.createElement('h3');
    title.textContent = layer.title;
    const description = document.createElement('p');
    description.textContent = layer.description;
    const flow = document.createElement('div');
    flow.className = 'flow';
    layer.nodes.forEach((label, index) => {
      if (index) {
        const arrow = document.createElement('b');
        arrow.textContent = '→';
        arrow.setAttribute('aria-hidden', 'true');
        flow.append(arrow);
      }
      const node = document.createElement('span');
      node.className = 'node';
      node.textContent = label;
      flow.append(node);
    });

    const terminal = document.createElement('div');
    terminal.className = 'terminal';
    terminal.textContent = layer.example;
    workspace.replaceChildren(title, description, flow, terminal);
    status.textContent = '';
    runButton.disabled = false;
    if (!reducedMotion.matches) {
      workspace.animate?.([{ opacity: .55 }, { opacity: 1 }], { duration: 160, easing: 'ease-out' });
    }
  }

  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => selectTab(tab));
    tab.addEventListener('keydown', event => {
      let next;
      if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
      if (event.key === 'ArrowLeft') next = (index + tabs.length - 1) % tabs.length;
      if (event.key === 'Home') next = 0;
      if (event.key === 'End') next = tabs.length - 1;
      if (next === undefined) return;
      event.preventDefault();
      tabs[next].focus();
      selectTab(tabs[next]);
    });
  });

  runButton.addEventListener('click', async () => {
    const current = ++run;
    runButton.disabled = true;
    const nodes = workspace.querySelectorAll('.node');
    nodes.forEach(node => node.classList.remove('on'));
    for (const node of nodes) {
      if (current !== run) return;
      node.classList.add('on');
      status.textContent = 'Exploring ' + node.textContent + '…';
      if (!reducedMotion.matches) await new Promise(resolve => setTimeout(resolve, 160));
    }
    if (current === run) {
      status.textContent = 'Layer demonstration complete.';
      runButton.disabled = false;
    }
  });

  tabs[0].parentElement.hidden = false;
  runButton.parentElement.hidden = false;
}

const progress = document.querySelector('.progress span');
const contents = document.querySelector('.toc');
if (progress || contents) {
  const sections = contents ? [...contents.querySelectorAll('a')].map(link => ({
    link,
    section: document.getElementById(link.hash.slice(1)),
  })).filter(entry => entry.section) : [];
  const header = document.querySelector('.header');
  let frame = 0;
  let currentLink;
  function updateReadingPosition() {
    frame = 0;
    const scrollableHeight = document.documentElement.scrollHeight - innerHeight;
    if (progress) {
      const proportion = scrollableHeight > 0 ? scrollY / scrollableHeight : 1;
      progress.style.transform = 'scaleX(' + Math.min(1, Math.max(0, proportion)) + ')';
    }
    if (!sections.length) return;

    const headerHeight = header.offsetHeight;
    const readingLine = headerHeight + Math.min(150, innerHeight * .19);
    let active = sections[0];
    let fragment;
    for (const entry of sections) {
      const top = entry.section.getBoundingClientRect().top;
      if (top <= readingLine) active = entry;
      if (entry.link.hash === location.hash) {
        const destination = Math.max(0, Math.min(scrollableHeight, scrollY + top - headerHeight - 20));
        if (Math.abs(scrollY - destination) <= 4) fragment = entry;
      }
    }
    if (scrollableHeight > 0 && scrollY >= scrollableHeight - 2) active = sections.at(-1);
    const link = (fragment || active).link;
    if (currentLink !== link) {
      currentLink?.removeAttribute('aria-current');
      link.setAttribute('aria-current', 'location');
      currentLink = link;
    }
    if (contents.clientHeight) {
      contents.style.setProperty('--toc-offset', link.offsetTop + 'px');
      contents.style.setProperty('--toc-height', link.offsetHeight + 'px');
      contents.classList.add('has-current');
    }
  }
  function scheduleReadingUpdate() {
    if (!frame) frame = requestAnimationFrame(updateReadingPosition);
  }
  window.addEventListener('scroll', scheduleReadingUpdate, { passive: true });
  window.addEventListener('resize', scheduleReadingUpdate);
  window.addEventListener('hashchange', scheduleReadingUpdate);
  document.querySelector('.toc-menu')?.addEventListener('toggle', scheduleReadingUpdate);
  if ('ResizeObserver' in window) {
    const article = document.querySelector('.article');
    if (article) new ResizeObserver(scheduleReadingUpdate).observe(article);
  }
  updateReadingPosition();
}
