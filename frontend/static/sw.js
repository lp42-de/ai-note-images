const CACHE_NAME = 'ai-note-v8';

const PRECACHE_URLS = [
	'/',
	'/find',
	'/system'
];

self.addEventListener('install', (event) => {
	event.waitUntil(
		caches.open(CACHE_NAME).then((cache) => cache.addAll(PRECACHE_URLS))
	);
	self.skipWaiting();
});

self.addEventListener('activate', (event) => {
	event.waitUntil(
		caches.keys().then((names) =>
			Promise.all(
				names.filter((name) => name !== CACHE_NAME).map((name) => caches.delete(name))
			)
		)
	);
	self.clients.claim();
});

self.addEventListener('fetch', (event) => {
	const url = new URL(event.request.url);

	// API requests — pass through (handled by offline-client)
	if (url.pathname.startsWith('/api/')) {
		return;
	}

	// Immutable assets — cache-first (hashed filenames)
	if (url.pathname.startsWith('/_app/immutable/')) {
		event.respondWith(
			caches.match(event.request).then((cached) =>
				cached || fetch(event.request).then((res) => {
					const clone = res.clone();
					caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
					return res;
				})
			)
		);
		return;
	}

	// HTML pages — network-first with cache fallback
	if (event.request.mode === 'navigate') {
		event.respondWith(
			fetch(event.request)
				.then((res) => {
					const clone = res.clone();
					caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
					return res;
				})
				.catch(() => caches.match(event.request).then((cached) => cached || caches.match('/')))
		);
		return;
	}

	// Other assets — stale-while-revalidate
	event.respondWith(
		caches.match(event.request).then((cached) => {
			const fetchPromise = fetch(event.request).then((res) => {
				const clone = res.clone();
				caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
				return res;
			});
			return cached || fetchPromise;
		})
	);
});
