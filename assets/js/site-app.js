/**
 * Site-wide theme and Progressive Web App controls.
 */
(function () {
    'use strict';

    const rootPath = typeof ROOT_PATH === 'string' ? ROOT_PATH : '';

    function currentTheme() {
        return document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light';
    }

    function updateThemeUi() {
        const isDark = currentTheme() === 'dark';
        document.querySelectorAll('[data-theme-toggle]').forEach(button => {
            button.setAttribute('aria-label', isDark ? 'Use light mode' : 'Use dark mode');
            button.setAttribute('aria-pressed', String(isDark));
        });
        const themeColor = document.querySelector('meta[name="theme-color"]');
        if (themeColor) themeColor.content = isDark ? '#0f172a' : '#1e40af';
    }

    function setTheme(theme, persist) {
        document.documentElement.dataset.theme = theme;
        document.documentElement.style.colorScheme = theme;
        if (persist) localStorage.setItem('make-qr-theme', theme);
        updateThemeUi();
    }

    function bindThemeButtons() {
        document.querySelectorAll('[data-theme-toggle]').forEach(button => {
            if (button.dataset.bound === 'true') return;
            button.dataset.bound = 'true';
            button.addEventListener('click', () => {
                setTheme(currentTheme() === 'dark' ? 'light' : 'dark', true);
            });
        });
        updateThemeUi();
    }

    function addPwaMetadata() {
        if (!document.querySelector('link[rel="manifest"]')) {
            const manifest = document.createElement('link');
            manifest.rel = 'manifest';
            manifest.href = rootPath + 'manifest.webmanifest';
            document.head.append(manifest);
        }
        if (!document.querySelector('meta[name="theme-color"]')) {
            const themeColor = document.createElement('meta');
            themeColor.name = 'theme-color';
            document.head.append(themeColor);
        }
        if (!document.querySelector('meta[name="apple-mobile-web-app-capable"]')) {
            const capable = document.createElement('meta');
            capable.name = 'apple-mobile-web-app-capable';
            capable.content = 'yes';
            document.head.append(capable);
        }
        if (!document.querySelector('meta[name="apple-mobile-web-app-title"]')) {
            const title = document.createElement('meta');
            title.name = 'apple-mobile-web-app-title';
            title.content = 'Creator QR';
            document.head.append(title);
        }
        if (!document.querySelector('link[rel="apple-touch-icon"]')) {
            const icon = document.createElement('link');
            icon.rel = 'apple-touch-icon';
            icon.href = rootPath + 'apple-touch-icon.png';
            document.head.append(icon);
        }
        updateThemeUi();
    }

    function isStandalone() {
        return window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true;
    }

    const ua = navigator.userAgent;
    // iPads report themselves as Macs, but Macs have no touch screen
    const isIos = /iphone|ipad|ipod/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
    const isAndroid = /android/i.test(ua);
    const isMac = !isIos && /Macintosh/.test(ua);
    const isFirefox = /firefox|fxios/i.test(ua);
    const isInApp = /FBAN|FBAV|FB_IAB|Instagram|Zalo|Line\/|MicroMessenger|TikTok|musical_ly|; wv\)/i.test(ua);
    const isMacSafari = isMac && /Safari/.test(ua) && !/Chrome|Chromium|Edg|Firefox/.test(ua);

    const openInBrowser = {
        steps: [
            'Open the menu of this app (••• or ⋮).',
            `Choose “Open in browser”${isIos ? ' or “Open in Safari”' : ' or “Open in Chrome”'}.`,
            'Open the menu on this site again and tap the same button.'
        ],
        note: 'You are viewing the site inside another app, which cannot do this.'
    };

    function installHelp() {
        if (isInApp) return openInBrowser;
        if (isIos) {
            return {
                steps: [
                    'Tap the Share button (a square with an arrow pointing up). If you cannot see it, tap ••• first.',
                    'Scroll down and tap “Add to Home Screen”.',
                    'Tap “Add”.'
                ],
                note: 'If your browser does not show “Add to Home Screen”, open this page in Safari.'
            };
        }
        if (isAndroid) {
            return {
                steps: [
                    'Open the browser menu (⋮ or ☰).',
                    'Tap “Install app” or “Add to Home screen”.',
                    'Confirm with “Install” or “Add”.'
                ],
                note: 'Already installed? Look for Creator QR in your app list.'
            };
        }
        if (isMacSafari) {
            return {
                steps: [
                    'In the menu bar at the top of the screen, click File.',
                    'Choose “Add to Dock”.',
                    'Click “Add”.'
                ],
                note: 'This needs macOS Sonoma or newer. On an older Mac, use Chrome or Edge.'
            };
        }
        if (isFirefox) {
            return {
                steps: [
                    'Open creatorqrcode.com in Chrome or Edge.',
                    'Click the install button at the top of the page.'
                ],
                note: 'Prefer to stay in Firefox? Add the page to your favorites instead.'
            };
        }
        return {
            steps: /Edg\//.test(ua) ? [
                'Open the browser menu (⋯) at the top right.',
                'Choose “More tools”, then “Apps”.',
                'Click “Install this site as an app”.'
            ] : [
                'Open the browser menu (⋮) at the top right.',
                'Choose “Cast, save, and share”.',
                'Click “Install page as app”.'
            ],
            note: 'Already installed? Open Creator QR from your list of apps.'
        };
    }

    function favoriteHelp() {
        if (isInApp) return openInBrowser;
        if (isIos) {
            return {
                steps: [
                    'Tap the Share button (a square with an arrow pointing up). If you cannot see it, tap ••• first.',
                    'Tap “Add to Favorites” or “Add Bookmark”.',
                    'Save it.'
                ]
            };
        }
        if (isAndroid) {
            return {
                steps: [
                    'Open the browser menu (⋮ or ☰).',
                    'Tap the star ☆ or “Add bookmark”.'
                ]
            };
        }
        return {
            keys: [isMac ? '⌘' : 'Ctrl', 'D'],
            steps: [`Press ${isMac ? 'Command' : 'Ctrl'} and D together.`, 'Click “Done” or “Save”.'],
            note: 'Browsers do not let a website add the bookmark for you.'
        };
    }

    function showHelp(title, help) {
        const dialog = document.createElement('dialog');
        if (!dialog.showModal) {
            alert([title, ...help.steps, help.note || ''].join('\n'));
            return;
        }
        const add = (parent, tag, className, text) => {
            const el = document.createElement(tag);
            if (className) el.className = className;
            if (text) el.textContent = text;
            parent.append(el);
            return el;
        };
        dialog.className = 'sh-dialog';
        dialog.setAttribute('aria-labelledby', 'sh-dialog-title');
        const box = add(dialog, 'div', 'sh-dialog-box');
        add(box, 'h2', '', title).id = 'sh-dialog-title';
        if (help.keys) {
            const keys = add(box, 'p', 'sh-dialog-keys');
            keys.setAttribute('aria-hidden', 'true');
            help.keys.forEach((key, i) => {
                if (i) keys.append(' + ');
                add(keys, 'kbd', '', key);
            });
        }
        const list = add(box, 'ol');
        help.steps.forEach(step => add(list, 'li', '', step));
        if (help.note) add(box, 'p', 'sh-dialog-note', help.note);
        const close = add(box, 'button', '', 'Got it');
        close.type = 'button';
        close.addEventListener('click', () => dialog.close());
        dialog.addEventListener('click', event => { if (event.target === dialog) dialog.close(); });
        dialog.addEventListener('close', () => dialog.remove());
        document.querySelectorAll('.sh-dialog').forEach(old => old.remove());
        document.body.append(dialog);
        dialog.showModal();
    }

    async function installApp() {
        const offer = window.installPromptEvent;
        if (!offer) {
            showHelp('Install Creator QR Code', installHelp());
            return;
        }
        // The browser accepts each offer only once
        window.installPromptEvent = null;
        try {
            await offer.prompt();
        } catch (error) {
            showHelp('Install Creator QR Code', installHelp());
        }
    }

    function bindAppButtons() {
        const inApp = isStandalone();
        [['[data-install-app]', installApp],
            ['[data-add-favorite]', () => showHelp('Add to favorites', favoriteHelp())]
        ].forEach(([selector, action]) => {
            document.querySelectorAll(selector).forEach(button => {
                button.hidden = inApp;
                if (button.dataset.bound === 'true') return;
                button.dataset.bound = 'true';
                button.addEventListener('click', action);
            });
        });
    }

    function registerServiceWorker() {
        if (!('serviceWorker' in navigator) || location.protocol === 'file:') return;
        const register = () => navigator.serviceWorker.register(rootPath + 'sw.js', {scope: rootPath || './'})
            .catch(error => console.warn('Service worker registration failed:', error));
        // This script loads late, so the load event may already be over
        if (document.readyState === 'complete') register();
        else window.addEventListener('load', register);
    }

    window.addEventListener('appinstalled', () => {
        window.installPromptEvent = null;
        document.querySelectorAll('[data-install-app]').forEach(button => { button.hidden = true; });
    });

    addPwaMetadata();
    bindThemeButtons();
    bindAppButtons();
    registerServiceWorker();
    document.addEventListener('templatesLoaded', () => {
        bindThemeButtons();
        bindAppButtons();
    });
})();
