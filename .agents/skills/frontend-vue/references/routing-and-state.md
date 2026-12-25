## Guidelines

- Use Pinia setup stores (`defineStore('name', () => { ... })`) for cross-component state and always destructure state/getters using `storeToRefs(store)` (actions can be destructured directly).
- Define Vue Router 4 routes with lazy dynamic imports (`() => import('./View.vue')`), typed route `meta` (`requiresAuth`, `roles`), and a `beforeEach` guard enforcing redirects cleanly.
- Centralize HTTP calls in a shared Axios instance with `baseURL`, explicit `timeout`, `withCredentials`, and interceptors for `401` handling and RFC 7807 errors.
- Never destructure reactive Pinia state directly or scatter raw `axios` calls with hardcoded URLs inside components.

## Patterns

### Pinia Setup Store & `beforeEach` Auth Guard

```ts
import { defineStore } from 'pinia';
import { computed, ref } from 'vue';

export const useAuthStore = defineStore('auth', () => {
  const user = ref<{ id: string; roles: string[] } | null>(null);
  const isAuthenticated = computed(() => user.value !== null);
  return { user, isAuthenticated };
});

router.beforeEach((to) => {
  const auth = useAuthStore();
  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return { name: 'login', query: { redirect: to.fullPath } };
  }
});
```

## Verification

- Verify unauthenticated navigation to `requiresAuth` routes redirects to `login`.
- Verify Pinia state remains reactive (always use `storeToRefs`).
- Report failed or skipped checks.
