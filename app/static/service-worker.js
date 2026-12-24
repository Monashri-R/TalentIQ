
const CACHE_NAME = "talentiq-v2";

const APP_FILES = [
    "/static/css/style.css"
];

// Install and cache essential styling
self.addEventListener("install", event => {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(cache => cache.addAll(APP_FILES))
            .then(() => self.skipWaiting())
    );
});

// Activate the new service worker
self.addEventListener("activate", event => {
    event.waitUntil(
        caches.keys().then(keys =>
            Promise.all(
                keys
                    .filter(key => key !== CACHE_NAME)
                    .map(key => caches.delete(key))
            )
        ).then(() => self.clients.claim())
    );
});

// Serve cached static resources when offline
self.addEventListener("fetch", event => {
    const request = event.request;

    if (
        request.method !== "GET" ||
        !request.url.startsWith(self.location.origin + "/static/")
    ) {
        return;
    }

    event.respondWith(
        caches.match(request).then(cachedResponse => {
            return cachedResponse ||
                fetch(request);
        })
    );
});
