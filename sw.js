// 北京地铁实时客流监控 PWA Service Worker
const CACHE_NAME = 'metro-pwa-v1';
const STATIC_CACHE = 'metro-static-v1';
const DYNAMIC_CACHE = 'metro-dynamic-v1';

// 需要缓存的静态资源
const STATIC_ASSETS = [
  '/',
  '/index.html',
  '/manifest.json',
  '/sw.js',
  '/icons/icon-192.png',
  '/icons/icon-512.png'
];

// 安装事件 - 缓存静态资源
self.addEventListener('install', (event) => {
  console.log('[SW] 安装 Service Worker');
  event.waitUntil(
    caches.open(STATIC_CACHE)
      .then((cache) => {
        console.log('[SW] 缓存静态资源');
        return cache.addAll(STATIC_ASSETS);
      })
      .then(() => self.skipWaiting())
  );
});

// 激活事件 - 清理旧缓存
self.addEventListener('activate', (event) => {
  console.log('[SW] 激活 Service Worker');
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames
          .filter((name) => name !== STATIC_CACHE && name !== DYNAMIC_CACHE)
          .map((name) => caches.delete(name))
      );
    }).then(() => self.clients.claim())
  );
});

// 请求拦截 - 缓存优先策略
self.addEventListener('fetch', (event) => {
  const { request } = event;
  const url = new URL(request.url);

  // 对于静态资源，使用缓存优先策略
  if (STATIC_ASSETS.some(asset => url.pathname.endsWith(asset) || url.pathname === asset)) {
    event.respondWith(
      caches.match(request).then((cachedResponse) => {
        if (cachedResponse) {
          return cachedResponse;
        }
        return fetch(request).then((networkResponse) => {
          return caches.open(STATIC_CACHE).then((cache) => {
            cache.put(request, networkResponse.clone());
            return networkResponse;
          });
        });
      })
    );
    return;
  }

  // 对于其他请求，使用网络优先策略
  event.respondWith(
    fetch(request)
      .then((networkResponse) => {
        // 缓存成功的响应
        if (networkResponse && networkResponse.status === 200) {
          const responseClone = networkResponse.clone();
          caches.open(DYNAMIC_CACHE).then((cache) => {
            cache.put(request, responseClone);
          });
        }
        return networkResponse;
      })
      .catch(() => {
        // 网络失败时，尝试从缓存获取
        return caches.match(request).then((cachedResponse) => {
          if (cachedResponse) {
            return cachedResponse;
          }
          // 返回离线页面（如果有）
          return caches.match('/offline.html');
        });
      })
  );
});

// 后台同步事件（用于数据更新）
self.addEventListener('sync', (event) => {
  console.log('[SW] 后台同步触发:', event.tag);
  if (event.tag === 'sync-flow-data') {
    event.waitUntil(syncFlowData());
  }
});

// 推送通知事件
self.addEventListener('push', (event) => {
  console.log('[SW] 收到推送消息');
  const options = {
    body: event.data ? event.data.text() : '北京地铁客流更新',
    icon: '/icons/icon-192.png',
    badge: '/icons/icon-72.png',
    vibrate: [100, 50, 100],
    data: {
      dateOfArrival: Date.now(),
      primaryKey: 1
    },
    actions: [
      { action: 'view', title: '查看详情' },
      { action: 'close', title: '关闭' }
    ]
  };
  event.waitUntil(
    self.registration.showNotification('北京地铁客流监控', options)
  );
});

// 通知点击事件
self.addEventListener('notificationclick', (event) => {
  console.log('[SW] 通知被点击');
  event.notification.close();
  if (event.action === 'view') {
    event.waitUntil(clients.openWindow('/'));
  }
});

// 同步客流数据（后台同步）
async function syncFlowData() {
  try {
    // 这里可以添加数据同步逻辑
    console.log('[SW] 同步客流数据');
  } catch (error) {
    console.error('[SW] 同步失败:', error);
  }
}

console.log('[SW] Service Worker 脚本已加载');
