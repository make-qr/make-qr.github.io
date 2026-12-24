const CACHE_NAME = 'make-qr-v12';
const CORE_ASSETS = [
    '/',
    '/index.html',
    '/404.html',
    '/blog/',
    '/manifest.webmanifest',
    '/assets/css/tailwind.min.css',
    '/assets/css/style.css',
    '/assets/css/site-header.css',
    '/assets/js/template-loader.js',
    '/assets/js/header-loader.js',
    '/assets/js/navigation.js',
    '/assets/js/site-app.js',
    '/assets/js/qr-generator.js',
    '/assets/shared/header.html',
    '/assets/shared/footer.html',
    '/assets/images/app-icon.svg',
    '/assets/images/app-icon-192.png',
    '/assets/images/app-icon-512.png',
    '/assets/images/app-icon-maskable-512.png',
    '/apple-touch-icon.png',
    '/calculators/',
    '/calculators/assets/css/styles.css',
    '/calculators/assets/css/home.css',
    '/calculators/assets/css/make-qr-integration.css',
    '/calculators/assets/js/script.js',
    '/calculators/assets/js/search-index.js',
    '/calculators/assets/js/search.js',
    '/calculators/assets/js/make-qr-integration.js'
];

// Code from other sites that the QR generator needs to work offline
const CDN_ASSETS = [
    'https://cdn.jsdelivr.net/npm/qr-code-styling@1.9.2/lib/qr-code-styling.js',
    'https://cdnjs.cloudflare.com/ajax/libs/jscolor/2.4.5/jscolor.min.js'
];

self.addEventListener('install', event => {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(async cache => {
                await cache.addAll(CORE_ASSETS);
                // A blocked outside file must not stop the rest from working
                await Promise.allSettled(CDN_ASSETS.map(asset => cache.add(asset)));
            })
            .then(() => self.skipWaiting())
    );
});

self.addEventListener('activate', event => {
    event.waitUntil(
        caches.keys()
            .then(keys => Promise.all(
                keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key))
            ))
            .then(() => self.clients.claim())
    );
});

self.addEventListener('fetch', event => {
    const request = event.request;
    if (request.method !== 'GET') return;

    const url = new URL(request.url);
    if (CDN_ASSETS.includes(url.href)) {
        event.respondWith(caches.match(url.href).then(cached => cached || fetch(request)));
        return;
    }
    if (url.origin !== self.location.origin) return;

    if (request.mode === 'navigate') {
        event.respondWith(
            fetch(request)
                .then(response => {
                    const copy = response.clone();
                    caches.open(CACHE_NAME).then(cache => cache.put(request, copy));
                    return response;
                })
                .catch(async () => (
                    await caches.match(request)
                    || await caches.match('/')
                    || await caches.match('/404.html')
                ))
        );
        return;
    }

    event.respondWith(
        caches.match(request).then(cached => {
            const network = fetch(request).then(response => {
                if (response.ok) {
                    const copy = response.clone();
                    caches.open(CACHE_NAME).then(cache => cache.put(request, copy));
                }
                return response;
            });
            // Offline, an older copy of the same file is better than none
            return cached || network.catch(async error => {
                const older = await caches.match(request, {ignoreSearch: true});
                if (older) return older;
                throw error;
            });
        })
    );
});
