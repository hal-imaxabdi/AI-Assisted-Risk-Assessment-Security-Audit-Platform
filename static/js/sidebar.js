(() => {
    const toggle = document.querySelector('.nav-toggle');
    if (!toggle) return;

    document.querySelectorAll('.nav-item').forEach(item => {
        item.title = item.textContent.replace(/\s+/g, ' ').trim();
    });

    const setFolded = folded => {
        document.body.classList.toggle('nav-folded', folded);
        toggle.setAttribute('aria-expanded', String(!folded));
        toggle.setAttribute('aria-label', folded ? 'Expand sidebar' : 'Collapse sidebar');
    };

    let saved = null;
    try { saved = localStorage.getItem('navFolded'); } catch {}
    setFolded(saved === null ? window.innerWidth < 900 : saved === '1');

    toggle.addEventListener('click', () => {
        const folded = !document.body.classList.contains('nav-folded');
        setFolded(folded);
        try { localStorage.setItem('navFolded', folded ? '1' : '0'); } catch {}
    });
})();

(() => {
    const groups = document.querySelectorAll('.nav-group');
    const folded = () => document.body.classList.contains('nav-folded');

    const setOpen = (group, open) => {
        group.classList.toggle('open', open);
        group.querySelector('.nav-parent').setAttribute('aria-expanded', String(open));
    };
    const closeAll = () => groups.forEach(group => setOpen(group, false));

    groups.forEach(group => {
        const parent = group.querySelector('.nav-parent');
        parent.addEventListener('click', () => {
            const open = !group.classList.contains('open');
            closeAll();
            setOpen(group, open);
            if (open && folded()) {
                const sub = group.querySelector('.nav-sub');
                const top = Math.min(parent.getBoundingClientRect().top, window.innerHeight - sub.scrollHeight - 8);
                sub.style.top = `${top}px`;
            }
        });
    });

    if (folded()) closeAll();
    document.querySelector('.nav-toggle')?.addEventListener('click', closeAll);
    document.addEventListener('click', event => {
        if (folded() && !event.target.closest('.nav-group')) closeAll();
    });
    document.addEventListener('keydown', event => {
        if (event.key === 'Escape') closeAll();
    });
})();
