/**
 * Navigation scripts for Creator QR Code
 */
function initSiteHeader() {
    const header = document.querySelector('.sh');
    if (!header) return;
    const menuBtn = header.querySelector('.sh-menu-btn');
    const nav = header.querySelector('.sh-nav');
    const groups = Array.from(header.querySelectorAll('.sh-group'));
    const wide = window.matchMedia('(min-width: 1024px)');
    const canHover = window.matchMedia('(hover: hover)');

    function setGroup(group, open) {
        group.classList.toggle('is-open', open);
        group.querySelector('button').setAttribute('aria-expanded', String(open));
    }

    function closeGroups(except) {
        groups.forEach(group => { if (group !== except) setGroup(group, false); });
    }

    function setMenu(open) {
        header.classList.toggle('is-open', open);
        document.documentElement.classList.toggle('sh-lock', open);
        menuBtn.setAttribute('aria-expanded', String(open));
        menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
        // Keep keyboard and screen reader users inside the open menu
        Array.from(document.body.children).forEach(el => {
            if (el !== header && el.tagName !== 'SCRIPT') el.inert = open;
        });
        if (open) {
            closeGroups();
            setGroup(header.querySelector('.sh-group.is-current') || groups[0], true);
            nav.scrollTop = 0;
        }
    }

    // Mark the page the visitor is on
    const here = location.pathname.replace(/index\.html$/, '');
    groups.forEach(group => {
        group.querySelectorAll('a').forEach(link => {
            if (link.pathname.replace(/index\.html$/, '') === here) {
                link.setAttribute('aria-current', 'page');
                group.classList.add('is-current');
            }
        });
    });
    // A page that is not in the menu still belongs to a group
    if (!header.querySelector('.is-current')) {
        const parents = Array.from(document.querySelectorAll('.breadcrumb a')).map(a => a.pathname);
        const root = here.replace(/[^/]*$/, '');
        const group = groups.find(g => {
            const first = g.querySelector('.sh-all a').pathname;
            return first !== '/' && (parents.includes(first) || first === root);
        });
        if (group) group.classList.add('is-current');
    }

    menuBtn.addEventListener('click', () => setMenu(!header.classList.contains('is-open')));
    nav.addEventListener('click', e => {
        if (e.target.closest('a') && header.classList.contains('is-open')) setMenu(false);
    });

    groups.forEach(group => {
        const btn = group.querySelector('button');
        let closeTimer;
        let openedByHover = 0;
        btn.addEventListener('click', () => {
            const open = group.classList.contains('is-open');
            // The mouse has just opened this list, so a click should not close it again
            if (wide.matches && open && Date.now() - openedByHover < 500) return;
            closeGroups(group);
            setGroup(group, !open);
            if (!wide.matches && !open) {
                const top = btn.getBoundingClientRect().top - nav.getBoundingClientRect().top;
                if (top < 0) nav.scrollTop += top;
            }
        });
        group.addEventListener('pointerenter', e => {
            clearTimeout(closeTimer);
            if (!wide.matches || !canHover.matches || e.pointerType !== 'mouse' || group.classList.contains('is-open')) return;
            openedByHover = Date.now();
            closeGroups(group);
            setGroup(group, true);
        });
        group.addEventListener('pointerleave', e => {
            if (!wide.matches || e.pointerType !== 'mouse') return;
            closeTimer = setTimeout(() => setGroup(group, false), 180);
        });
        group.addEventListener('focusout', e => {
            if (wide.matches && e.relatedTarget && !group.contains(e.relatedTarget)) setGroup(group, false);
        });
    });

    document.addEventListener('click', e => {
        if (wide.matches && !e.target.closest('.sh-group')) closeGroups();
    });
    document.addEventListener('keydown', e => {
        if (e.key !== 'Escape') return;
        if (header.classList.contains('is-open')) {
            setMenu(false);
            menuBtn.focus();
        } else if (wide.matches) {
            const open = groups.find(group => group.classList.contains('is-open'));
            if (open) {
                if (open.contains(document.activeElement)) open.querySelector('button').focus();
                setGroup(open, false);
            }
        }
    });
    wide.addEventListener('change', () => {
        setMenu(false);
        closeGroups();
    });
    window.addEventListener('pageshow', e => { if (e.persisted) setMenu(false); });
}

function initTabNavigation() {
    const tabButtons = document.querySelectorAll('.tab-btn[data-target]');
    const tabContents = document.querySelectorAll('.tab-content');

    if (tabButtons.length === 0 || tabContents.length === 0) return;

    tabButtons.forEach(button => {
        button.addEventListener('click', function () {
            const targetId = this.getAttribute('data-target');
            if (!targetId) return;

            tabButtons.forEach(btn => btn.classList.remove('bg-blue-600', 'text-white'));
            tabContents.forEach(content => content.classList.remove('active'));

            this.classList.add('bg-blue-600', 'text-white');
            const target = document.getElementById(targetId);
            if (target) target.classList.add('active');
        });
    });
}

function updateCopyrightYear() {
    const yearElement = document.getElementById('current-year');
    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }
}

function initNavigation() {
    if (initNavigation.initialized) return;
    initNavigation.initialized = true;
    initSiteHeader();
    initTabNavigation();
    updateCopyrightYear();
}
initNavigation.initialized = false;

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initNavigation);
} else {
    initNavigation();
}
